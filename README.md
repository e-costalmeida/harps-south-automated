<div align="center">

# 🔭 HARPS-South Data Downloader & Processor

### Automated spectral retrieval, data processing, and coordinate validation for HARPS-South observations.

<img src="https://media3.giphy.com/media/v1.Y2lkPTc5MGI3NjExb2FoOW05dWc1c2duZmJxeWtudDd3aDJleHRxdWUzNnF3ZTVjcTd3MCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/26gskf95cHOTlQOL6/giphy.gif" width="280" alt="Astronomer observing the stars">

<br>

![Python](https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Automation](https://img.shields.io/badge/Automation-Data%20Processing-blueviolet?style=for-the-badge)
![Astronomy](https://img.shields.io/badge/Field-Astronomy-6A5ACD?style=for-the-badge)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

</div>

---

## 🌌 Overview

**HARPS-South Data Downloader & Processor** is a Python-based tool designed to automate the acquisition, processing, and validation of stellar spectra from the [ESO Science Archive Facility](https://archive.eso.org/).

The workflow combines observational data retrieved from the HARPS-South archive with stellar coordinates and information from the [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/).

The script automates the download of the available spectra, converts the downloaded files into one-dimensional (1D) spectra, and checks their coordinates against the NASA Exoplanet Archive to identify possible target identification inconsistencies.

This additional validation step is particularly important because some spectra in the archive may contain incorrect target identifications.

## ✨ Features

- **Automated Data Retrieval:** Downloads HARPS-South spectra using the ESO archive search results.
- **Batch Processing:** Processes multiple stellar targets from a single input dataset.
- **Spectral Conversion:** Converts downloaded spectral files into one-dimensional (1D) spectra.
- **Coordinate Validation:** Compares the coordinates associated with HARPS-South observations against reference coordinates from the NASA Exoplanet Archive.
- **Data Quality Control:** Identifies potential inconsistencies in stellar target identification.
- **Reproducible Workflow:** Organizes data acquisition and processing into an automated pipeline.

## 📂 Repository Structure

```text
HARPS-South/
│
├── Harps-South.py              # Automated download, processing, and validation
├── south.txt                   # List of stellar identifiers
├── nasa_Exoplanet_archive.csv  # Confirmed exoplanet database
├── harps-website.png           # ESO archive search instructions
├── README.md                   # Project documentation
└── LICENSE                     # MIT License
```

## 🚀 Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/e-costalmeida/HARPS-South.git
```

### 2. Prepare the input data

The workflow requires three main input files:

| File | Description |
|---|---|
| `south.txt` | List of stellar identifiers previously selected and searched in the HARPS-South archive. |
| `south_eso.csv` | Search results exported from the ESO Science Archive Facility. |
| `nasa_Exoplanet_archive.csv` | Reference database containing information about confirmed exoplanets. |

**Important:** The `south_eso.csv` file must be obtained manually through the ESO archive website before running the Python script.

### 3. Retrieve the HARPS-South search results

Follow the instructions below to generate `south_eso.csv`.

**Step 1 — Access the ESO Science Archive**

Open the [ESO Archive Search Interface](https://archive.eso.org/wdb/wdb/adp/phase3_main/form).

**Step 2 — Configure the output preferences**

Click on **Output Preferences** (pink) and select:

- `ascii csv/download`

**Step 3 — Select the product category**

Under **Product Category** (orange), select:

- `spectrum`

**Step 4 — Select the instrument**

Under **Instrument** (blue), select:

- `HARPS`

**Step 5 — Upload the stellar identifiers**

Under the input section, click **Choose File** (green) and upload:

- `south.txt`

**Step 6 — Perform the search**

Click **Search** (red) to retrieve the available observations.

Download the search results in CSV format and save the file as:

`south_eso.csv`

<div align="center">

<img src="harps-website.png" width="100%" alt="ESO Science Archive interface showing the HARPS-South search configuration">

<sub>ESO Science Archive interface — color-coded instructions for retrieving HARPS-South observations.</sub>

</div>

### 4. Run the Python script

Once `south_eso.csv` and `nasa_Exoplanet_archive.csv` are available, execute:

```bash
python Harps-South.py
```

The script will:

1. Read the ESO archive search results.
2. Download the corresponding available HARPS-South spectra.
3. Convert the downloaded files into one-dimensional (1D) spectra.
4. Retrieve the reference stellar coordinates from the NASA Exoplanet Archive.
5. Compare the coordinates to check whether the downloaded spectra correspond to the expected stellar targets.

## 🔬 Scientific Context

**HARPS-South** (High Accuracy Radial velocity Planet Searcher for the Southern hemisphere) is a high-resolution spectrograph designed for precise stellar radial velocity measurements.

Its observational data are valuable for several areas of astrophysical research, including:

- Stellar characterization.
- Exoplanet detection and characterization.
- Radial velocity measurements.
- Stellar spectroscopy.
- Spectral analysis and parameter determination.

Combining observational data with independent reference catalogs is an important step in ensuring the reliability and consistency of astronomical datasets.

This project incorporates an additional coordinate validation procedure using the NASA Exoplanet Archive, helping identify possible target identification errors in the observational data.

## 🛠️ Technologies & Data Sources

### Technologies

- **Python** — scripting, automation, and data processing.
- **Web Scraping** — automated interaction with the ESO archive.
- **Data Processing** — spectral file conversion.
- **Coordinate Validation** — cross-checking observational data against reference catalogs.

### Data Sources

- [ESO Science Archive Facility](https://archive.eso.org/) — HARPS-South observational spectra and search results.
- [NASA Exoplanet Archive](https://exoplanetarchive.ipac.caltech.edu/) — confirmed exoplanet database and reference stellar coordinates.

## 📚 Citation

If you use this code in your research, scientific work, or publications, please cite the associated research article:

**[Read the research article — The Astronomical Journal (2026)](https://scixplorer.org/abs/2026AJ....172...96C/abstract)**

Please provide appropriate credit to the scientific work associated with this software when using it in academic research or derived publications.

## 📜 License

This project is distributed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

---

<div align="center">

### ✨ Exploring the stars, one spectrum at a time. ✨

Made with curiosity and Python. 🪐

**[GitHub Profile](https://github.com/e-costalmeida)**

</div>
