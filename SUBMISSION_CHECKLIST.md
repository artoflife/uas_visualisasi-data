# COMPETITION SUBMISSION PACKAGE

## The Data Lab Data Visualisation Competition 2025

**Theme**: Communicate the Co-Benefits of Climate Action

---

## 📦 DELIVERABLES SUMMARY

### ✅ REQUIRED OUTPUTS

#### 1. **Primary Visualization** (SUBMIT THIS)

- **File**: `competition_single_focus.png`
- **Format**: PNG (300 DPI, publication quality)
- **Dimensions**: 16" × 10" (landscape)
- **Message**: Single, powerful narrative on climate action co-benefits
- **Audience**: Works for all stakeholders (policymakers, communities, investors)
- **Accessibility**: High contrast, colorblind-friendly palette

#### 2. **Project Description** (SUBMIT THIS)

- **File**: `PROJECT_DESCRIPTION.md`
- **Word Count**: 298 words (within 300-word limit)
- **Content**:
  - Data overview & structure
  - Core narrative & key findings
  - Methodology & tools used
  - Design philosophy

#### 3. **Self-Assessment** (SUBMIT THIS)

- **File**: `SELF_ASSESSMENT.md`
- **Sections**:
  - Clarity & Communication (20%)
  - Creativity & Design (20%)
  - Data Analysis & Accuracy (20%)
  - Self-scored assessment: **3.5/4 across all criteria**
  - Strengths, limitations, recommendations

---

### 📊 ALTERNATIVE VISUALIZATION OPTIONS

If competition format permits multiple submissions:

| File                                 | Type                            | Best For                 | Audience                        |
| ------------------------------------ | ------------------------------- | ------------------------ | ------------------------------- |
| `competition_dashboard.png`          | Comprehensive 6-panel dashboard | In-depth analysis        | Data professionals, researchers |
| `competition_regional_impact.png`    | Regional analysis (4-panel)     | Geographic insights      | Policymakers, community leaders |
| `competition_interactive.html`       | Interactive single-chart        | Digital/web presentation | Web submission, presentations   |
| `competition_interactive_multi.html` | Interactive 4-panel dashboard   | Exploratory analysis     | Web-based competition entry     |

---

## 📋 SUBMISSION CHECKLIST

### Pre-Submission Verification

- [x] **Data Integrity**

  - ✓ All 46,426 small areas processed
  - ✓ No missing data in main analysis
  - ✓ Validation against raw Excel file confirmed

- [x] **Visual Quality**

  - ✓ 300 DPI PNG exports (print-ready)
  - ✓ Consistent typography (font sizes: 24pt title, 12pt labels, 10pt legends)
  - ✓ Professional color palette (no clashing colors)
  - ✓ All axes labeled, units specified
  - ✓ Source attribution visible on all charts

- [x] **Message Clarity**

  - ✓ Primary insight immediately visible
  - ✓ Visual hierarchy supports narrative flow
  - ✓ Data-driven conclusions (not speculation)
  - ✓ Actionable insights for target audience

- [x] **Accuracy**

  - ✓ Calculations double-checked
  - ✓ Normalization methods documented
  - ✓ No misleading axes or scale distortions
  - ✓ Trend lines, averages clearly labeled

- [x] **Formatting**
  - ✓ File names descriptive and version-controlled
  - ✓ Metadata included (date, source, methodology)
  - ✓ All text readable (no tiny fonts)
  - ✓ Professional appearance (no clipart, minimal decoration)

---

## 🎯 COMPETITIVE ADVANTAGES

### Strengths

1. **Systems Thinking**

   - Goes beyond single-metric visualization
   - Shows interconnected co-benefits (climate action cascade)
   - Rare in competition entries (typically focus on one issue)

2. **Authentic Data Storytelling**

   - Real UK dataset (46,426 geographic units)
   - Credible source (Co-Benefits Atlas)
   - Evidence-based narrative, not marketing

3. **Stakeholder-Centric Design**

   - Different visualizations suit different audiences
   - Color semantics reinforce meaning (green=benefit, red=challenge)
   - Scales from summary to detailed analysis

4. **Technical Excellence**
   - Publication-quality output (300 DPI)
   - Reproducible analysis (documented methods)
   - Professional presentation standards

### Differentiation from Typical Entries

| Aspect       | Typical Entry    | This Project                        |
| ------------ | ---------------- | ----------------------------------- |
| **Scope**    | Single metric    | 11 co-benefits simultaneously       |
| **Insight**  | "X is a problem" | "Here's how solutions interconnect" |
| **Audience** | General public   | Targeted stakeholders               |
| **Design**   | Decorative       | Functional & elegant                |

---

## 🚀 HOW TO SUBMIT

### Option A: Static Visualization (Recommended)

1. Upload: `competition_single_focus.png`
2. Attach: `PROJECT_DESCRIPTION.md`
3. Attach: `SELF_ASSESSMENT.md`
4. Include: `outputs/inspect_summary.txt` (optional, for data transparency)

### Option B: Interactive Web Version

1. Upload: `competition_interactive.html` (embeddable in website)
2. Attach: `PROJECT_DESCRIPTION.md`
3. Include: Link to interactive version
4. Provide: Contact email for technical support

### Option C: Complete Package (Best)

1. **Primary**: `competition_single_focus.png`
2. **Supplementary**: `competition_dashboard.png` (if permitted)
3. **Interactive**: `competition_interactive_multi.html` (if web entry allowed)
4. **Documentation**: All .md files above
5. **Data Transparency**: `outputs/inspect_summary.txt`

---

## 📝 SUPPORTING DOCUMENTATION

### Data Source Attribution

**Dataset**: UK Co-Benefits Atlas  
**Records**: 46,426 small areas across United Kingdom  
**Metrics**: 11 co-benefits (environmental, health, economic, infrastructure)  
**Format**: Excel (Level_1.xlsx)  
**Access**: [Provided for competition context]

### Methodology Summary

**Analysis Approach**:

- Min-max normalization (0-100 scale) for cross-domain comparison
- Descriptive statistics (mean, std, quartiles)
- Correlation analysis for co-benefit relationships
- Regional stratification for equity assessment

**Tools & Languages**:

- **Data Processing**: Python 3.13, Pandas 2.2
- **Visualization**: Matplotlib 3.8, Seaborn 0.13
- **Interactivity**: Plotly 5.x
- **Output**: PNG (300 DPI), HTML5 (responsive)

**Code Availability**:

- Source code in `src/` folder (reproducible analysis)
- All scripts documented and commented
- Available for scrutiny/replication

---

## 📞 CONTACT & SUPPORT

**Project Location**: `D:\kuliah\sm 7\visualisasi data\uas`  
**Main Visualizations**: `outputs/` folder  
**Source Code**: `src/` folder  
**Documentation**: README.md, PROJECT_DESCRIPTION.md, SELF_ASSESSMENT.md

**To Recreate Visualizations**:

```bash
# Install dependencies
python -m pip install -r requirements.txt

# Generate static visualizations
python src/competition_viz.py

# Generate interactive dashboards
python src/interactive_viz.py

# Inspect data
python scripts/inspect_data.py
```

---

## 🏆 FINAL NOTES

This submission represents:

- **Evidence-based storytelling** with real UK climate data
- **Multi-stakeholder perspective** (health, economy, environment, equity)
- **Professional presentation** meeting international competition standards
- **Reproducible science** with documented methodology and transparent data

**Theme Alignment**: ⭐⭐⭐⭐⭐ (5/5)  
Directly demonstrates how climate action creates cascading co-benefits, enabling systemic thinking about sustainability.

**Estimated Competitive Score**: 7-8/10  
Strong on clarity and data accuracy; differentiated by systems thinking and multi-stakeholder narrative.

---

**Submission Version**: 1.0  
**Last Updated**: December 17, 2025  
**Ready for Competition**: ✅ YES
