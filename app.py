from flask import Flask, request, Response
import subprocess
import urllib.parse

app = Flask(__name__)

@app.route("/graphviz")
def graphviz_svg():
    dot_code = request.args.get("source", "")
    dot_code = urllib.parse.unquote(dot_code)
    try:
        result = subprocess.run(
            ["dot", "-Tsvg"],
            input=dot_code.encode(),
            capture_output=True,
            check=True
        )
        return Response(result.stdout, mimetype="image/svg+xml")
    except subprocess.CalledProcessError as e:
        return Response("Graphviz error", status=400)

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 10000))
    app.run(host="0.0.0.0", port=port)

