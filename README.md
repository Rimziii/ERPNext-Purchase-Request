# Purchase Approval

A small ERPNext app built on the Frappe Framework. Employees raise purchase requests with a list of items, a manager approves or rejects them, and a report shows how many requests each department has in each status.

I built it to practise ERPNext development: DocTypes, client and server scripts, workflows, script reports and a REST API.

## What it includes

- **DocTypes:** Purchase Request (main form) and Purchase Request Item (child table).
- **Client script (JavaScript):** calculates each item amount (quantity x rate) and the request total on the form. Shows a banner on rejected requests.
- **Server script (Python):** validates before saving. It needs at least one item, quantity and rate above 0, and a reason when the total is above 100000. It also recalculates all amounts on the server.
- **Workflow:** Draft, Pending Approval, Approved, Rejected. Employees submit requests, Purchase Managers approve or reject.
- **Script report:** Requests by Department. Uses MariaDB SQL to group requests by department and status, with a count and total amount. Has a department filter.
- **REST API:** a whitelisted Python method that returns all pending requests as JSON.

## Roles

| Role | Can do |
| --- | --- |
| Employee | Create and edit requests, submit them for approval |
| Purchase Manager | Approve or reject requests that are pending |
| System Manager | Everything |

## Requirements

- Frappe Bench with Frappe and ERPNext version-15
- Python 3.10 or newer
- MariaDB

## Install

```bash
cd ~/frappe-bench
bench get-app https://github.com/Rimziii/purchase_approval --branch main
bench --site yoursite install-app purchase_approval
bench --site yoursite migrate
```

Installing the app also loads the workflow, the Purchase Manager role and the workflow states from the `fixtures` folder.

## Try it

1. Create a user with the Employee role and another with the Purchase Manager role.
2. Log in as the employee, open Purchase Request, add items and save. Click Actions, then Submit for Approval.
3. Log in as the manager, open the request and click Actions, then Approve or Reject.
4. Open the report Requests by Department from the search bar.

## REST API

Generate an API key and secret for a user (User, then API Access), then call:

```bash
curl -H "Authorization: token API_KEY:API_SECRET" \
  http://localhost:8000/api/method/purchase_approval.purchase_approval.doctype.purchase_request.purchase_request.get_pending_requests
```

The response is JSON with the name, requester, department, total amount and date of each request in Pending Approval.

Frappe also gives every DocType a standard API, for example `/api/resource/Purchase Request`.

## Project structure

```text
purchase_approval/
  hooks.py                          app settings and fixtures list
  fixtures/                         workflow, role, workflow states and actions
  purchase_approval/
    doctype/
      purchase_request/             form definition, client script (.js), server script (.py)
      purchase_request_item/        child table definition
    report/
      requests_by_department/       script report (.py, .js, .json)
```

## Built with

Python, JavaScript, MariaDB, Frappe Framework, ERPNext

## License

MIT
