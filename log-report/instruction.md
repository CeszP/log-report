There's an Apache-style access log at /app/access.log. Parse it and write a
summary report to /app/report.json as a JSON object with these fields:

1. total_requests — integer count of all log lines processed
2. unique_ips — integer count of distinct client IP addresses
3. top_path — string, the most frequently requested path

Success criteria:
1. /app/report.json exists and is valid JSON
2. total_requests matches the number of log lines in /app/access.log
3. unique_ips matches the number of distinct client IPs in the log
4. top_path matches the most-requested path in the log