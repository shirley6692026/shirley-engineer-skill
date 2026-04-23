# Architecture Patterns Reference

## Modular Architecture

```
project/
├── src/
│   ├── module_a/
│   │   ├── __init__.py
│   │   └── core.py
│   ├── module_b/
│   │   ├── __init__.py
│   │   └── core.py
│   └── shared/
│       └── utils.py
├── tests/
│   ├── test_module_a.py
│   └── test_module_b.py
└── docs/
    └── api.md
```

## Microservices Architecture

```
service-a/
├── Dockerfile
├── src/
└── tests/

service-b/
├── Dockerfile
├── src/
└── tests/

api-gateway/
├── nginx.conf
└── src/
```

## Monolithic Architecture

```
app/
├── controllers/
├── models/
├── services/
├── utils/
└── tests/
```
