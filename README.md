# 💎 Gemstone Classification
### End-to-End Modular ML Pipeline

> A production-ready image classification system that identifies **87 distinct gemstone categories** using transfer learning with **EfficientNetB0** and a live **Gradio** web interface.

---

## 🌟 Overview

This project automates gemstone identification from images through a fully modular, configuration-driven pipeline — from raw data ingestion to a deployed prediction interface.

| | |
|---|---|
| **Dataset** | 87 gemstone classes |
| **Model** | EfficientNetB0 (ImageNet → fine-tuned) |
| **Interface** | Gradio web app |
| **Stack** | Python · TensorFlow/Keras · Gradio · Modal |

---

## 📂 Project Structure

```
GEMSTONES_END_TO_END/
│
├── config/
│   └── config.yaml              # Artifact & data path configurations
│
├── src/
│   ├── components/              # Pipeline stage implementations
│   ├── config/                  # YAML → entity configuration manager
│   ├── constants/               # Logger setup & static variables
│   ├── entity/                  # Pydantic data classes for config objects
│   ├── pipeline/                # Stage orchestration scripts
│   ├── utils/                   # Shared helper functions (I/O, formatting)
│   └── research_notebooks/      # Experimental Jupyter notebooks
│
├── schema.yaml                  # Data validation & format rules
├── params.yaml                  # Model hyperparameters & training settings
├── main.py                      # Pipeline entry point
├── app.py                       # Gradio interface entry point
└── requirements.txt             # Project dependencies
```

---

## ⚙️ Pipeline Stages

Each stage is fully independent and can be run individually or as part of the full flow.

| # | Stage | Description |
|---|-------|-------------|
| 1 | **Data Ingestion** | Automates data retrieval, extraction, and folder setup |
| 2 | **Data Validation** | Verifies dataset integrity against `schema.yaml` |
| 3 | **Data Transformation** | Resizing, normalization, and augmentation |
| 4 | **Model Trainer** | EfficientNetB0 setup, fine-tuning, and checkpointing |
| 5 | **Model Evaluation** | Logs Accuracy & Loss metrics for quality tracking |

---

## 🚀 Getting Started

### Installation

```bash
git clone https://github.com/Enyo2004/Gemstones-Prediction-End-To-End.git
cd GEMSTONES_END_TO_END
pip install -r requirements.txt
# for cuda usage (optional) BETTER PERFORMANCE IN FINE-TUNING# 
pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu124
```

### Run the Training Pipeline

```bash
python main.py
```

### Launch the Web App

```bash
python app.py
```

---

## 🛠️ Configuration

The entire project is **configuration-driven** — no source code changes needed. Simply edit `params.yaml`:

```yaml
# params.yaml
data_transformation:
  batch_size: 32
  label_mode: int
  image_size: 224
  validation_split: 0.20
  seed: 42


model_trainer: 
  fine_tune: "no"
  initial_epoch: 20 
  total_epochs: 25
  batch_size: 32


model_evaluation: 
  mlflow_tracking: "False"
```

| Parameter | Description |
|-----------|-------------|
| `batch_size` | Controls batch size of images |
| `total_epochs - initial_epochs` | This is equal to the fine-tuning epochs to train (total_epochs - initial_epoch) |
| `mlflow_tracking` | Tracking the Model performance with dagshub|

---

## 📈 Logging

Detailed logs are generated at every pipeline stage.

```
logs/
└── YYYY-MM-DD_HH-MM-SS.log
```

Logger is configured in `src/constants/logger.py`. Check logs to monitor progress and diagnose issues.

---
