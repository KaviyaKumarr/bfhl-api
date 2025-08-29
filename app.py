from flask import Flask, request, jsonify
import re

app = Flask(__name__)


FULL_NAME = "kaviya_kumar"        
DOB = "31102004"              
EMAIL = "kaviya.kumar2022a@vitstudent.ac.in"        
ROLL_NUMBER = "22BEC0970"       

@app.route("/bfhl", methods=["POST"])
def process_data():
    try:
        data = request.get_json()

        if not data or "data" not in data:
            return jsonify({"is_success": False, "error": "Invalid input"}), 400

        input_array = data["data"]

        even_numbers = []
        odd_numbers = []
        alphabets = []
        special_characters = []
        total_sum = 0
        concat_chars = []

        for item in input_array:
            if re.match(r"^-?\d+$", item): 
                num = int(item)
                total_sum += num
                if num % 2 == 0:
                    even_numbers.append(str(num))
                else:
                    odd_numbers.append(str(num))
            elif item.isalpha():
                alphabets.append(item.upper())
                concat_chars.append(item)
            else:
                special_characters.append(item)

   
        concat_string = ""
        rev = concat_chars[::-1]
        for i, ch in enumerate(rev):
            if i % 2 == 0:
                concat_string += ch.upper()
            else:
                concat_string += ch.lower()

        response = {
            "is_success": True,
            "user_id": f"{FULL_NAME}_{DOB}",
            "email": EMAIL,
            "roll_number": ROLL_NUMBER,
            "odd_numbers": odd_numbers,
            "even_numbers": even_numbers,
            "alphabets": alphabets,
            "special_characters": special_characters,
            "sum": str(total_sum),
            "concat_string": concat_string
        }

        return jsonify(response), 200

    except Exception as e:
        return jsonify({"is_success": False, "error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
