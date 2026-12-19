app_name = "purchase_approval"
app_title = "Purchase Approval"
app_publisher = "Akanksha Dubey"
app_description = "Purchase request approval app built on the Frappe Framework and ERPNext"
app_email = "dubeyakanksha581@gmail.com"
app_license = "mit"

# Department (used by Purchase Request) comes from ERPNext
required_apps = ["erpnext"]

# Records stored in the database that must ship with the app.
# Loaded on install-app and migrate from the fixtures folder.
fixtures = [
	{"dt": "Role", "filters": [["name", "in", ["Purchase Manager"]]]},
	{"dt": "Workflow State", "filters": [["name", "in", ["Draft", "Pending Approval"]]]},
	{"dt": "Workflow Action Master", "filters": [["name", "in", ["Submit for Approval"]]]},
	{"dt": "Workflow", "filters": [["name", "in", ["Purchase Request Approval"]]]},
]
