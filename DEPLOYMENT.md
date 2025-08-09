# FitFusion Deployment Guide

## Streamlit Cloud Deployment

### Prerequisites
1. GitHub account
2. Streamlit Cloud account (free at https://share.streamlit.io/)

### Deployment Steps

1. **Push to GitHub**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   git branch -M main
   git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
   git push -u origin main
   ```

2. **Deploy on Streamlit Cloud**
   - Go to https://share.streamlit.io/
   - Sign in with GitHub
   - Click "New app"
   - Select your repository
   - Set the main file path to: `app.py`
   - Click "Deploy!"

### File Structure
```
dataviz/
├── app.py                    # Main application
├── requirements.txt          # Python dependencies
├── .streamlit/
│   └── config.toml         # Streamlit configuration
├── data/
│   └── gym_members_exercise_tracking.csv  # Data file
└── DEPLOYMENT.md           # This file
```

### Troubleshooting

**Common Issues:**

1. **Data file not found**
   - Ensure `gym_members_exercise_tracking.csv` is in the `data/` folder
   - The app will try multiple file paths automatically

2. **Import errors**
   - Check that all packages in `requirements.txt` are compatible
   - Try updating to latest versions if needed

3. **Memory issues**
   - The app uses caching to optimize performance
   - Large datasets may need optimization

### Local Testing
```bash
pip install -r requirements.txt
streamlit run app.py
```

### Environment Variables (if needed)
- No environment variables required for this app
- All data is included in the repository

### Support
If you encounter issues:
1. Check the Streamlit Cloud logs
2. Test locally first
3. Ensure all files are committed to GitHub
