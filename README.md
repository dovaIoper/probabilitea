# Engineering Data Analysis Laboratory
MATH 14 educational extension by Cordova, Alyzza Reema M., BSCpE 3-2.

## Run locally
Install Python 3.10 or newer. Extract the ZIP, open a terminal in the extracted folder, then run:

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
Open the local URL printed in the terminal. Use the sidebar to select activities and switch between Assignment and Custom modes. Reset inputs restores defaults. Download CSV tables and original scripts from the relevant pages.

The app imports functions from `original_solutions/` without modifying the academic scripts. `downloads/` holds the original ZIP and digital manual reference. `.streamlit/` holds the theme. `tests/` contains numerical smoke tests. Run `python -m unittest discover -s tests` from this folder.

For deployment, upload the extracted folder (including hidden config) to a GitHub repository, then select app.py as the entry point in Streamlit Community Cloud. No deployment has been performed. If imports fail, install dependencies in the same Python environment used to launch Streamlit. On macOS use python3 if python is unavailable.

## Verification limitations
Streamlit was unavailable in the build environment and dependency installation failed because network access was unavailable. Browser rendering, widget interactions and downloads have not been runtime-tested. The app is a first implementation, not a fully verified release. Some explanations are condensed and the original assignment console output is provided for detailed reference. Activity 3 exports separate tables rather than a combined text summary. Mean confidence intervals compare the three assignment levels. The original manual PDF is a digital reference, not handwritten work.

## ProbabiliTea redesign
Run from this folder with `python3 -m streamlit run app.py`. The original six scripts and downloads are retained. Original SVG café art and CSS are bundled locally. The rain toggle is visual only; cat interactions and loyalty stamps are session-based. Stamps are self-marked, not graded. The entrance uses a screen change, not a cinematic door animation. Streamlit browser testing is still required. Activity 2 label mismatch is fixed.

## v2.1 UI polish
Updated app.py and assets/style.css; added assets/matcha.png and assets/mochi.png from the supplied pixel-art references (background removed, cropped). Original calculation modules unchanged. Six mathematical unit tests and Python syntax check passed. Streamlit is unavailable in the build environment; browser and responsive checks remain to be performed locally.

## v2.2 — contrast and ambient companions
The existing Matcha and Mochi artwork is reused in a decorative bottom strip. Cats glide, pause and breathe; the supplied sleeping artwork is not a walking sprite sheet. Toggle Show café cats in the sidebar to hide the strip. Reduced-motion preferences disable movement. Pet selection, feeding and petting controls were removed; academic loyalty stamps remain. Theme and chart colors were refined. Browser verification is still required, particularly the reserved strip and canvas table rendering across Streamlit versions.

## v2.3
Single Matcha vector sprite with timed idle/run/jump/fall/wall poses, reduced-motion support, one-time stamp animation, local serif/sans typography, and removal of the manual PDF download. Original calculation modules retained. Browser verification pending.

## v2.4 — A Little More Life & Learning
- All six activities include context, objectives, an expandable formula/graph guide, and interpretations based on current inputs.
- Georgia and system sans-serif form the primary typography pair.
- Sidebar starts expanded; native collapsed control has a visible Study menu label on supported Streamlit versions.
- Matcha pauses on hover and reacts to clicks/taps with a short hop and hearts using CSS. No pet care system.
- Existing calculations, exports, loyalty logic and source modules retained.
- Local browser verification is required for the native sidebar selectors and HTML/CSS companion interaction. The environment used to build this archive lacks Streamlit.
