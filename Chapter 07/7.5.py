from flask import Flask, request, jsonify
app = Flask(__name__)
# Simulated database of users and their files
files_db = {
    "1234": {"owner": "user1", "file_name": "user1_document.pdf"},
    "5678": {"owner": "user2", "file_name": "user2_document.pdf"},}
current_user = "user1"
@app.route('/download', methods=['GET'])
def download_file():
    file_id = request.args.get('file_id')
    file_info = files_db.get(file_id)
    if file_info:
        return jsonify({"file_name": file_info["file_name"]})
    Else:
        return jsonify({"error": "File not found"}), 404
if __name__ == '__main__':
    app.run(debug=True)
