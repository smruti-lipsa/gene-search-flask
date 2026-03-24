from flask import Flask, render_template, request
from Bio import Entrez

Entrez.email = "your_email@gmail.com"


app = Flask(__name__)

@app.route("/")
def home():
    return render_template("lab.html")

@app.route("/search", methods=["POST"])
def search():
    gene_query = request.form.get("gene")
    
    # Search for Gene IDs
    handle = Entrez.esearch(db="gene", term=gene_query, retmax=5)
    record = Entrez.read(handle)
    handle.close()
    ids = record["IdList"]
    
    results = []
    if ids:
        # Fetch summaries in one batch request
        id_string = ",".join(ids)
        summary_handle = Entrez.esummary(db="gene", id=id_string)
        summary_data = Entrez.read(summary_handle)
        summary_handle.close()
        
        gene_summaries = summary_data["DocumentSummarySet"]["DocumentSummary"]
        for info in gene_summaries:
            results.append({
                "name": info.get("Name", "N/A"),
                "description": info.get("Description", "No description"),
                "organism": info.get("Orgname", "Unknown")
            })

    return render_template("results.html", results=results)

if __name__ == "__main__":
    app.run(debug=True)