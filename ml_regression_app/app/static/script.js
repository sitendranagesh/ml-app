async function calculatePrice() {
    const sqft = parseFloat(document.getElementById('sqft').value);
    const bedrooms = parseInt(document.getElementById('bedrooms').value);
    const age = parseFloat(document.getElementById('age').value);
    const resultBox = document.getElementById('result');
    const priceDisplay = document.getElementById('price-display');

    try {
        const response = await fetch('/api/predict', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ sqft: sqft, bedrooms: bedrooms, age: age })
        });

        const data = await response.json();

        if (response.ok) {
            priceDisplay.innerText = data.formatted_price;
            resultBox.style.display = 'block';
        } else {
            alert("Error calculating price. Check inputs.");
        }
    } catch (error) {
        alert("Network error connecting to the prediction engine.");
    }
}