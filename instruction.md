Analyze the Apache-style access log located at /app/access.log.

Generate a JSON report at /app/report.json.

Success criteria:

1. Create /app/report.json.
2. The file must contain valid JSON.
3. The JSON object must contain exactly these keys:
   - total_requests
   - unique_ips
   - top_path
4. Populate them as follows:
   - total_requests: total number of log entries.
   - unique_ips: number of distinct client IP addresses.
   - top_path: the most frequently requested request path.

No additional keys or output files are required.