const URL = process.env.CORENOVA_AUDIT_URL || "https://audit.corenovacloud.com/v1/scan/iam";
const resp = await fetch(URL, {
  method: "POST",
  headers: { "content-type": "application/json" },
  body: JSON.stringify({
    policy: { Version: "2012-10-17", Statement: [{ Effect: "Allow", Action: "*", Resource: "*" }] },
  }),
});
console.log(JSON.stringify(await resp.json(), null, 2));
