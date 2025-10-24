document.getElementById('predictionForm').addEventListener('submit', function(event) {
    event.preventDefault();
    
    const data = {
        temperature: parseFloat(document.getElementById('temperature').value),
        humidity: parseFloat(document.getElementById('humidity').value),
        population_density: parseFloat(document.getElementById('population_density').value),
        vaccination_rate: parseFloat(document.getElementById('vaccination_rate').value),
        historical_cases: parseInt(document.getElementById('historical_cases').value)
    };
    
    fetch('/predict', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(data)
    })
    .then(response => response.json())
    .then(result => {
        document.getElementById('result').innerText = result.prediction;
    })
    .catch(error => {
        console.error('Error:', error);
        document.getElementById('result').innerText = 'An error occurred. Please try again.';
    });
});