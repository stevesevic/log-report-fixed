Analyze the web server access log at /app/access.log and write a summary of the traffic to /app/report.json. Treat the log as read-only input.

Every entry in the log counts toward all three values below, regardless of its HTTP status code — including entries that returned an error such as 401.

The output must be a single valid JSON object with exactly three keys: "total_requests" (integer), "unique_ips" (integer), and "top_path" (string).

Success criteria:

Success criteria:

1. /app/report.json exists and parses as valid JSON.
2. The top-level value is an object with exactly three keys: "total_requests", "unique_ips", and "top_path". No extras, nothing missing.
3. "total_requests" is an integer: the number of request entries in the log.
4. "unique_ips" is an integer: the count of distinct client IP addresses in the log.
5. "top_path" is a string: the request-line path that shows up in more entries than any other. Report it exactly as it appears in the log, with no HTTP method and no protocol version. On a tie for the highest count, report the path that sorts first lexicographically.
6. /app/access.log is unmodified.