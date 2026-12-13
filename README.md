# gbp-report 0.1.0

Generate printable Spanish reports locally from one location's Google Business Profile Performance API response. Python 3.10+ with no dependencies, network calls or tracking.

## Prueba rápida / Quick start

```sh
python report.py sample.json "Casa Brisa · Datos ficticios" 2026-11 > sample.html
python -m unittest
```

Open sample.html in a browser. Print to PDF to share. Abre el HTML y selecciona Imprimir para guardar en PDF.

## Real data / Datos reales

Supply the JSON response from [fetchMultiDailyMetricsTimeSeries](https://developers.google.com/my-business/reference/performance/rest/v1/locations/fetchMultiDailyMetricsTimeSeries) as the first argument. Use an existing authorized integration. OAuth and scheduling are external. Pass a business name and YYYY-MM. Keep client files outside this repository.

Se admiten CALL_CLICKS, WEBSITE_CLICKS, BUSINESS_DIRECTION_REQUESTS y BUSINESS_BOOKINGS. Cada fecha presente sin valor cuenta como cero. Las fechas ausentes quedan en ámbar y el total es parcial. Se omiten métricas sin datos y se rechazan fechas duplicadas por métrica.

## Contributing

Report issues in English or Spanish with synthetic examples only. Include a regression test with fixes. Independent project, unaffiliated with Google.
