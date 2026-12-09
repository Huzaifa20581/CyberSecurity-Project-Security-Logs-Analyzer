import pandas as pd
import streamlit as st

# Page Configuration
st.set_page_config(
    page_title="SecOps Log Control Panel", page_icon="🛡️", layout="wide"
)

# --- Sidebar Controls ---
with st.sidebar:
  st.header("⚙️ Control Panel")
  uploaded_file = st.file_uploader(
      "1. Upload Log File", type=["log", "txt", "csv"]
  )

  st.divider()
  st.subheader("2. View Filters")
  severity_filter = st.multiselect(
      "Filter Severity",
      options=["Severe", "Normal"],
      default=["Severe", "Normal"],
  )
  max_rows = st.slider(
      "Max Rows to Display", min_value=10, max_value=500, value=100, step=10
  )

  st.divider()
  st.caption("Phase 1: UI & Control Panel Prototype")

# --- Main Dashboard Header ---
st.title("🛡️ Cybersecurity Log Control Panel")
st.markdown("Monitor uploaded system logs, filter events, and export reports.")

# --- Phase 1 Dummy Processor (Reads file without real detection yet) ---
def load_placeholder_data(file):
  lines = file.read().decode("utf-8", errors="ignore").splitlines()
  records = []
  for idx, line in enumerate(lines, start=1):
    if not line.strip():
      continue
    # Placeholder logic: mark every 4th line as Severe just to test UI colors/charts
    status = "Severe" if idx % 4 == 0 else "Normal"
    records.append({
        "Line #": idx,
        "Status": status,
        "Source": "Pending Parser (Phase 2)",
        "Raw Log Entry": line.strip(),
    })
  return pd.DataFrame(records)


# --- Main Output Area ---
if uploaded_file is None:
  st.info(
      "👈 Upload a `.log` or `.txt` file from the left sidebar to activate the"
      " control panel."
  )

  # Show empty placeholder layout so the screen doesn't look broken
  col1, col2, col3 = st.columns(3)
  col1.metric("Total Logs Loaded", "0")
  col2.metric("Severe Events", "0")
  col3.metric("Normal Events", "0")
else:
  df = load_placeholder_data(uploaded_file)

  if df.empty:
    st.warning("The uploaded file contains no readable text.")
  else:
    # 1. KPI Summary Row
    total_count = len(df)
    severe_count = len(df[df["Status"] == "Severe"])
    normal_count = len(df[df["Status"] == "Normal"])

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Logs Loaded", total_count)
    col2.metric("🚨 Severe (Mock)", severe_count)
    col3.metric("✅ Normal (Mock)", normal_count)

    st.divider()

    # 2. Visual Overview & Log Table Split
    left_panel, right_panel = st.columns([1, 2])

    with left_panel:
      st.subheader("Event Distribution")
      st.bar_chart(df["Status"].value_counts())

    with right_panel:
      st.subheader("Log Feed Output")
      filtered_df = df[df["Status"].isin(severity_filter)].head(max_rows)

      def style_status(val):
        if val == "Severe":
          return "background-color: #ff4b4b; color: white; font-weight: bold;"
        return "background-color: #2ecc71; color: black;"

      st.dataframe(
          filtered_df.style.map(style_status, subset=["Status"]),
          use_container_width=True,
          height=350,
      )

    # 3. Export Control
    st.divider()
    csv_export = filtered_df.to_csv(index=False).encode("utf-8")
    st.download_button(
        label="📥 Export Current View (CSV)",
        data=csv_export,
        file_name="phase1_log_output.csv",
        mime="text/csv",
    )