Read the Apache-style access log at `/app/access.log` and write the summary report
to `/app/report.json`.

The report must be a JSON object with exactly these keys:

- `total_requests`: the total number of non-empty log entries in `/app/access.log`.
- `unique_ips`: the number of distinct client IP addresses in `/app/access.log`.
- `top_path`: the request path that appears most often in `/app/access.log`.

For the provided input, the correct report values are:

```json
{
  "total_requests": 6,
  "unique_ips": 3,
  "top_path": "/index.html"
}
```
