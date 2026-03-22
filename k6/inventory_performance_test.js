import http from 'k6/http';
import { check, sleep } from 'k6';
import { Rate, Trend } from 'k6/metrics';

const BASE_URL = __ENV.BASE_URL || 'http://127.0.0.1:5000';
const SCENARIO = (__ENV.SCENARIO || 'load').toLowerCase();
const PAUSE_SECONDS = Number(__ENV.PAUSE_SECONDS || 1);

const errorRate = new Rate('errors');
const getProductsDuration = new Trend('get_products_duration');
const getProductDuration = new Trend('get_product_duration');

const scenarioConfig = {
  smoke: {
    executor: 'constant-vus',
    vus: 5,
    duration: '20s',
    exec: 'readOnlyFlow',
  },
  load: {
    executor: 'constant-vus',
    vus: 100,
    duration: '1m',
    exec: 'readOnlyFlow',
  },
  stress: {
    executor: 'ramping-vus',
    startVUs: 20,
    stages: [
      { duration: '30s', target: 80 },
      { duration: '30s', target: 150 },
      { duration: '20s', target: 200 },
      { duration: '20s', target: 0 },
    ],
    gracefulRampDown: '10s',
    exec: 'readOnlyFlow',
  },
};

const activeScenario = scenarioConfig[SCENARIO] || scenarioConfig.load;

export const options = {
  scenarios: {
    selected: activeScenario,
  },
  thresholds: {
    http_req_failed: ['rate<0.02'],
    http_req_duration: ['p(95)<800'],
    get_products_duration: ['p(95)<600'],
  },
  summaryTrendStats: ['avg', 'min', 'med', 'p(90)', 'p(95)', 'max'],
};

export function setup() {
  const clearResponse = http.post(`${BASE_URL}/clear`);
  check(clearResponse, {
    'setup clear status 200': (r) => r.status === 200,
  });

  const seedProducts = [
    { name: 'Laptop QA', quantity: 8, price: 1299.99, description: 'Equipo para pruebas k6' },
    { name: 'Mouse QA', quantity: 25, price: 29.9, description: 'Periférico de prueba' },
    { name: 'Teclado QA', quantity: 14, price: 89.5, description: 'Teclado mecánico de prueba' },
  ];

  for (const product of seedProducts) {
    const createResponse = http.post(
      `${BASE_URL}/api/product`,
      JSON.stringify(product),
      { headers: { 'Content-Type': 'application/json' } }
    );

    check(createResponse, {
      'setup create status 201': (r) => r.status === 201,
    });
  }

  return { baseUrl: BASE_URL };
}

export function readOnlyFlow(data) {
  const productsResponse = http.get(`${data.baseUrl}/api/products`);
  getProductsDuration.add(productsResponse.timings.duration);

  const productsOk = check(productsResponse, {
    'GET /api/products status 200': (r) => r.status === 200,
    'GET /api/products devuelve lista': (r) => {
      const body = r.json();
      return Array.isArray(body.products);
    },
  });

  errorRate.add(!productsOk);

  let selectedId = null;
  if (productsResponse.status === 200) {
    const payload = productsResponse.json();
    if (payload.products && payload.products.length > 0) {
      selectedId = payload.products[Math.floor(Math.random() * payload.products.length)].id;
    }
  }

  if (selectedId !== null) {
    const productResponse = http.get(`${data.baseUrl}/api/product/${selectedId}`);
    getProductDuration.add(productResponse.timings.duration);

    const productOk = check(productResponse, {
      'GET /api/product/:id status 200': (r) => r.status === 200,
      'GET /api/product/:id success true': (r) => {
        const body = r.json();
        return body.success === true;
      },
    });

    errorRate.add(!productOk);
  }

  sleep(PAUSE_SECONDS);
}

export function teardown(data) {
  const clearResponse = http.post(`${data.baseUrl}/clear`);
  check(clearResponse, {
    'teardown clear status 200': (r) => r.status === 200,
  });
}

export function handleSummary(data) {
  return {
    'k6/results/summary.json': JSON.stringify(data, null, 2),
  };
}
