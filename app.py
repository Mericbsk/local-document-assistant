from core import search, answer
import web_common
EXAMPLE = {"documents": "## Travel policy\nEmployees may claim rail travel up to 120 EUR per trip.\n## Payment terms\nInvoices are paid within 30 days of receipt.\n## Leave policy\nAnnual leave requests should be submitted 10 days in advance.",
           "question": "When are invoices paid?"}
def run(data):
    q = data.get("question", "")
    hits = search(data.get("documents", ""), q)
    return {"hits": hits, **(answer(q, hits) if data.get("generate") is True else {})}
web_common.EXAMPLE = EXAMPLE
web_common.run = run
if __name__ == "__main__":
    web_common.serve()
