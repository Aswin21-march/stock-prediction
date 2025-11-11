# Stock Prediction Platform

A comprehensive web application for stock price prediction using LSTM neural networks with secure user authentication.

## Features

- **User Authentication**: Secure registration and login with JWT tokens
- **Stock Prediction**: LSTM-based machine learning model for price forecasting
- **Real-time Data**: Integration with Yahoo Finance API
- **Interactive Dashboard**: Charts and visualizations using Chart.js
- **Responsive Design**: Bootstrap-based UI that works on all devices
- **AWS Ready**: Complete deployment guide for AWS infrastructure

## Tech Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML, CSS, JavaScript, Bootstrap
- **Database**: SQLite (development) / PostgreSQL (production)
- **ML Framework**: TensorFlow/Keras
- **Authentication**: JWT tokens
- **Data Source**: Yahoo Finance API

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the Application

```bash
python app.py
```

### 3. Access the Platform

- Open http://localhost:5000
- Register a new account
- Login and start predicting stock prices

## Project Structure

```
stock-prediction/
├── app.py                 # Main Flask application
├── config.py             # Configuration settings
├── requirements.txt      # Python dependencies
├── templates/            # HTML templates
│   ├── base.html
│   ├── index.html
│   ├── register.html
│   ├── login.html
│   └── dashboard.html
├── static/               # Static assets
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── main.js
└── aws_deployment.md     # AWS deployment guide
```

## API Endpoints

### Authentication
- `POST /register` - User registration
- `POST /login` - User login

### Prediction
- `POST /predict` - Generate stock predictions (requires authentication)

### Pages
- `GET /` - Home page
- `GET /register` - Registration page
- `GET /login` - Login page
- `GET /dashboard` - Prediction dashboard

## Machine Learning Model

The platform uses an LSTM (Long Short-Term Memory) neural network for stock prediction:

- **Input**: 60 days of historical stock prices
- **Architecture**: 2 LSTM layers with dropout for regularization
- **Output**: Future price predictions for specified days
- **Data**: Real-time stock data from Yahoo Finance

## Security Features

- **Password Hashing**: Werkzeug security for password protection
- **JWT Tokens**: Secure authentication with expiration
- **Input Validation**: Client and server-side validation
- **SQL Injection Prevention**: Parameterized queries
- **HTTPS Ready**: SSL/TLS configuration for production

## AWS Deployment

See [aws_deployment.md](aws_deployment.md) for complete deployment instructions including:

- EC2 instance setup
- RDS database configuration
- Load balancer and auto-scaling
- SSL certificate setup
- Cost optimization strategies

## Environment Variables

For production deployment, set these environment variables:

```bash
SECRET_KEY=your-super-secret-production-key
DATABASE_URL=postgresql://username:password@host:port/database
FLASK_ENV=production
```

## Usage Examples

### Register a New User
```javascript
fetch('/register', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
        username: 'john_doe',
        email: 'john@example.com',
        password: 'secure123'
    })
})
```

### Make a Prediction
```javascript
fetch('/predict', {
    method: 'POST',
    headers: {
        'Content-Type': 'application/json',
        'Authorization': 'Bearer ' + token
    },
    body: JSON.stringify({
        symbol: 'AAPL',
        days: 30
    })
})
```

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For support and questions, please open an issue in the GitHub repository.