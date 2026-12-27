
from flask import Flask, render_template, request

# Create Flask application
app = Flask(__name__)

# Store enquiries temporarily
enquiries = []

# Homepage
@app.route("/")
def home():
    return render_template("index.html")


# Property listings page
@app.route("/properties")
def properties():
    return render_template("properties.html")


# Property enquiry page
@app.route("/enquiry", methods=["GET", "POST"])
def enquiry():

    if request.method == "POST":

        # Get form data
        name = request.form.get("name", "").strip()
        phone = request.form.get("phone", "").strip()
        email = request.form.get("email", "").strip()
        property_type = request.form.get("property_type", "").strip()
        location = request.form.get("location", "").strip()
        budget = request.form.get("budget", "").strip()
        message = request.form.get("message", "").strip()

        # Basic validation
        if not name or not phone or not email:
            return "Please fill in all required fields."

        if not phone.isdigit() or len(phone) != 10:
            return "Please enter a valid 10-digit phone number."

        # Store enquiry
        enquiry_data = {
            "name": name,
            "phone": phone,
            "email": email,
            "property_type": property_type,
            "location": location,
            "budget": budget,
            "message": message
        }

        enquiries.append(enquiry_data)

        # Display success page
        return render_template("result.html", name=name)

    # Display form when the request is GET
    return render_template("enquiry.html")


# Run application
if __name__ == "__main__":
    app.run(debug=True)

