# Agriculture Decision Support System (Agri Scenes)

Agriculture Decision Support System (Agri Scenes) brings together four Streamlit machine-learning demos and a Farmers agriculture website.

## Demos

- **Plant disease classifier** — classifies an uploaded leaf image as Healthy, Powdery, or Rust.
- **Crop price prediction** — estimates crop price from the selected crop, state, and cultivation inputs.
- **Crop recommendation** — recommends a crop from soil nutrients and weather inputs.
- **Crop yield prediction** — estimates yield from crop, soil, and weather inputs.
- **Farmers web interface** — static HTML, CSS, and JavaScript website in `Farmers-Agriculture-web-interface-using-HTML-CSS-JAVASCRIPT-main/`.

## Project folders

```text
Crop-Disease-Classifier-using-Machine-Learning--main/
Crop-Price-Prediction-Using-Machine-Learning-main/
Crop-Recommendation-using-Machine-learning--main/
  Crop-Recommendation-using-Machine-learning--main/
Crop-Yield-Prediction-using-Machine-Learning-main/
Farmers-Agriculture-web-interface-using-HTML-CSS-JAVASCRIPT-main/
```

The trained model artifacts are included. The local plant-disease image dataset is about 1.3 GB, so it is intentionally excluded from GitHub; it is not needed to run the saved-model classifier. To retrain the model, download the [Plant Disease Recognition dataset on Kaggle](https://www.kaggle.com/datasets/rashikrahmanpritom/plant-disease-recognition-dataset), review its license/terms, and place its `Train`, `Validation`, and `Test` directories under `Crop-Disease-Classifier-using-Machine-Learning--main/archive/` using the folder structure expected by the notebook.

## Run locally

Use Python 3.13 and install each app's dependencies from that app folder. Open a separate VS Code terminal for each Streamlit app and run:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Run the command from the relevant app folder. For crop recommendation, use the inner `Crop-Recommendation-using-Machine-learning--main` folder, where its `app.py` is located. Streamlit prints the local URL in the terminal.

To run the static Farmers website, open a terminal in its folder and run:

```powershell
python -m http.server 8000
```

Then visit `http://localhost:8000/home.html`.

## Live demos

- [Farmers Agriculture Website](https://shreyasullas.github.io/Agriculture_Decision_System_-Agri-Scenes-_project/home.html)
- [Plant Disease Classifier](https://miniproject-wqzccippseugpsqlrjnneh.streamlit.app/)
- [Crop Price Prediction](https://miniproject-nxhjbgrcu2etxmmhvprx7z.streamlit.app/)
- [Crop Recommendation](https://miniproject-dmkftnrgy2u3edke8nsv5e.streamlit.app/)
- [Crop Yield Prediction](https://miniproject-m9tworbswi38ww5impctwm.streamlit.app/)

The four model demos are deployed from this repository on Streamlit Community Cloud. The Farmers website is published from its project folder to GitHub Pages by the repository workflow.

For a resume, link to the [Agriculture Decision Support System (Agri Scenes) repository](https://github.com/Shreyasullas/Agriculture_Decision_System_-Agri-Scenes-_project) or one of the live demos above. Do not use `localhost` URLs on a resume; they only work on your computer.
