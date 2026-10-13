import streamlit as st

def apply_custom_css():
    st.markdown("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;500;600;700;800&family=JetBrains+Mono:wght@400;500;600&display=swap');

        /* Hide the Streamlit sidebar completely */
        [data-testid="stSidebar"], section[data-testid="stSidebar"], [data-testid="collapsedControl"] {
            display: none !important;
        }

        /* Global Background - Rich Deep Cyber Navy with Ambient Gradients */
        .stApp {
            font-family: 'Plus Jakarta Sans', sans-serif !important;
            background: 
                radial-gradient(ellipse 90% 55% at 50% -15%, rgba(30, 58, 138, 0.35) 0%, transparent 70%),
                radial-gradient(ellipse 65% 45% at 85% 15%, rgba(99, 102, 241, 0.18) 0%, transparent 60%),
                radial-gradient(ellipse 55% 35% at 15% 25%, rgba(14, 165, 233, 0.16) 0%, transparent 55%),
                #070A12 !important;
            color: #F1F5F9 !important;
        }

        /* Main layout container */
        .main .block-container {
            max-width: 1320px !important;
            padding-top: 1.8rem !important;
            padding-bottom: 4rem !important;
        }

        /* Header Hero Banner */
        .header-hero {
            background: linear-gradient(135deg, rgba(15, 23, 42, 0.85) 0%, rgba(30, 41, 59, 0.65) 100%);
            border: 1px solid rgba(255, 255, 255, 0.1);
            backdrop-filter: blur(20px);
            border-radius: 16px;
            padding: 22px 30px;
            margin-bottom: 24px;
            box-shadow: 0 10px 35px rgba(0, 0, 0, 0.45);
            display: flex;
            align-items: center;
            gap: 22px;
        }

        .header-hero-img {
            width: 74px;
            height: 74px;
            border-radius: 14px;
            box-shadow: 0 0 25px rgba(56, 189, 248, 0.45);
            border: 1.5px solid rgba(56, 189, 248, 0.6);
            object-fit: cover;
            flex-shrink: 0;
        }

        .hero-title {
            font-size: 32px;
            font-weight: 800;
            letter-spacing: -0.5px;
            background: linear-gradient(135deg, #FFFFFF 15%, #93C5FD 65%, #60A5FA 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            margin-bottom: 6px;
        }

        .hero-subtitle {
            font-size: 14px;
            color: #94A3B8;
            font-weight: 400;
            letter-spacing: 0.2px;
        }

        /* Search Form Card */
        div[data-testid="stForm"] {
            background: rgba(15, 23, 42, 0.8) !important;
            border: 1px solid rgba(56, 189, 248, 0.25) !important;
            border-radius: 14px !important;
            padding: 18px 22px !important;
            backdrop-filter: blur(16px) !important;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.4) !important;
            margin-bottom: 16px !important;
        }

        div[data-testid="stForm"]:focus-within {
            border-color: #38BDF8 !important;
            box-shadow: 0 0 25px rgba(56, 189, 248, 0.28) !important;
        }

        /* Text Input */
        div[data-testid="stTextInput"] input,
        div[data-testid="stNumberInput"] input {
            background: #0B0F19 !important;
            background-color: #0B0F19 !important;
            border: 1px solid rgba(56, 189, 248, 0.3) !important;
            border-radius: 10px !important;
            color: #F8FAFC !important;
            font-size: 14.5px !important;
            font-weight: 500 !important;
            padding: 12px 18px !important;
            font-family: 'JetBrains Mono', monospace !important;
            caret-color: #38BDF8 !important;
        }

        div[data-testid="stTextInput"] input:focus,
        div[data-testid="stNumberInput"] input:focus {
            border-color: #38BDF8 !important;
            box-shadow: 0 0 16px rgba(56, 189, 248, 0.4) !important;
            outline: none !important;
        }

        /* Text Area (Editable Scripts, Dockerfiles, Logs) */
        div[data-testid="stTextArea"] textarea,
        div[data-testid="stTextArea"] div[data-baseweb="textarea"],
        div[data-testid="stTextArea"] div[data-baseweb="base-input"] {
            background: #070B14 !important;
            background-color: #070B14 !important;
            border: 1px solid rgba(56, 189, 248, 0.35) !important;
            border-radius: 10px !important;
            color: #38BDF8 !important; /* Vivid cyan syntax text for maximum readability */
            font-size: 13.5px !important;
            font-weight: 500 !important;
            line-height: 1.6 !important;
            padding: 14px 16px !important;
            font-family: 'JetBrains Mono', monospace !important;
            caret-color: #38BDF8 !important;
            box-shadow: inset 0 2px 6px rgba(0, 0, 0, 0.5) !important;
        }

        div[data-testid="stTextArea"] textarea:focus,
        div[data-testid="stTextArea"] div[data-baseweb="base-input"]:focus-within {
            border-color: #38BDF8 !important;
            box-shadow: 0 0 18px rgba(56, 189, 248, 0.45) !important;
            color: #F8FAFC !important;
            outline: none !important;
        }

        /* Labels for text inputs, text areas, and dropdowns */
        div[data-testid="stTextArea"] label,
        div[data-testid="stTextInput"] label,
        div[data-testid="stSelectbox"] label,
        div[data-testid="stNumberInput"] label {
            color: #E2E8F0 !important;
            font-weight: 600 !important;
            font-size: 13.5px !important;
            margin-bottom: 6px !important;
        }

        /* Universal Button Styling (Catches all Streamlit button flavors & DOM structures) */
        div[data-testid="stButton"] button,
        .stButton > button,
        button[data-testid="stBaseButton-secondary"],
        button[data-testid="baseButton-secondary"],
        button[kind="secondary"] {
            background: #1E293B !important;
            background-color: #1E293B !important;
            border: 1px solid rgba(56, 189, 248, 0.35) !important;
            color: #F1F5F9 !important;
            border-radius: 8px !important;
            font-size: 13.5px !important;
            font-weight: 600 !important;
            padding: 9px 18px !important;
            transition: all 0.2s ease !important;
            box-shadow: 0 3px 10px rgba(0, 0, 0, 0.3) !important;
        }

        div[data-testid="stButton"] button:hover,
        .stButton > button:hover,
        button[data-testid="stBaseButton-secondary"]:hover,
        button[data-testid="baseButton-secondary"]:hover,
        button[kind="secondary"]:hover {
            background: rgba(56, 189, 248, 0.18) !important;
            background-color: rgba(56, 189, 248, 0.18) !important;
            border-color: #38BDF8 !important;
            color: #38BDF8 !important;
            box-shadow: 0 0 16px rgba(56, 189, 248, 0.4) !important;
            transform: translateY(-1px) !important;
        }

        /* Primary Search & Deploy Buttons */
        button[kind="primaryFormSubmit"],
        button[kind="primary"],
        button[data-testid="stBaseButton-primary"],
        button[data-testid="baseButton-primary"] {
            background: linear-gradient(135deg, #2563EB 0%, #4F46E5 100%) !important;
            background-color: #2563EB !important;
            border: 1px solid rgba(255, 255, 255, 0.25) !important;
            color: #FFFFFF !important;
            border-radius: 10px !important;
            font-weight: 700 !important;
            font-size: 14px !important;
            padding: 12px 24px !important;
            box-shadow: 0 4px 18px rgba(37, 99, 235, 0.45) !important;
            transition: all 0.2s ease !important;
        }

        button[kind="primaryFormSubmit"]:hover,
        button[kind="primary"]:hover,
        button[data-testid="stBaseButton-primary"]:hover,
        button[data-testid="baseButton-primary"]:hover {
            background: linear-gradient(135deg, #1D4ED8 0%, #4338CA 100%) !important;
            color: #FFFFFF !important;
            transform: translateY(-2px) !important;
            box-shadow: 0 6px 24px rgba(37, 99, 235, 0.65) !important;
        }

        /* Selectboxes & Dropdown Menus */
        div[data-testid="stSelectbox"] div[data-baseweb="select"],
        div[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
            background: #0B0F19 !important;
            background-color: #0B0F19 !important;
            color: #F8FAFC !important;
            border-color: rgba(56, 189, 248, 0.25) !important;
            border-radius: 8px !important;
        }

        ul[data-baseweb="menu"],
        li[data-baseweb="menu-item"] {
            background: #0F172A !important;
            background-color: #0F172A !important;
            color: #F8FAFC !important;
        }

        li[data-baseweb="menu-item"]:hover,
        li[data-baseweb="menu-item"][aria-selected="true"] {
            background: #1E293B !important;
            color: #38BDF8 !important;
        }

        /* Code Blocks & Preformatted Text */
        div[data-testid="stCodeBlock"],
        div[data-testid="stCodeBlock"] pre,
        div[data-testid="stCodeBlock"] code {
            background: #070B14 !important;
            background-color: #070B14 !important;
            color: #E2E8F0 !important;
            border: 1px solid rgba(255, 255, 255, 0.1) !important;
            border-radius: 8px !important;
            font-family: 'JetBrains Mono', monospace !important;
        }

        /* Top Metric Cards */
        .metric-card {
            background: rgba(15, 23, 42, 0.75);
            border: 1px solid rgba(255, 255, 255, 0.08);
            backdrop-filter: blur(14px);
            padding: 14px 8px;
            border-radius: 12px;
            text-align: center;
            box-shadow: 0 4px 20px rgba(0, 0, 0, 0.3);
            transition: transform 0.2s ease, border-color 0.2s ease;
            min-height: 105px;
            display: flex;
            flex-direction: column;
            justify-content: center;
            align-items: center;
            overflow: hidden;
            word-break: break-word;
            overflow-wrap: anywhere;
        }

        .metric-card:hover {
            transform: translateY(-3px);
            border-color: rgba(56, 189, 248, 0.35);
        }

        .metric-title {
            font-size: 11px;
            letter-spacing: 1px;
            color: #94A3B8;
            text-transform: uppercase;
            font-weight: 600;
            margin-bottom: 6px;
        }

        .metric-value {
            font-size: 18px;
            font-weight: 800;
            color: #F8FAFC;
            letter-spacing: -0.3px;
            line-height: 1.25;
            word-break: break-word;
            overflow-wrap: anywhere;
            max-width: 100%;
        }

        .metric-value-sm {
            font-size: 14px !important;
            font-weight: 700 !important;
            line-height: 1.25 !important;
        }

        .metric-value-xs {
            font-size: 11.5px !important;
            font-weight: 700 !important;
            line-height: 1.2 !important;
            letter-spacing: 0 !important;
        }

        /* Tabs Navigation */
        .stTabs [data-baseweb="tab-list"] {
            background-color: rgba(15, 23, 42, 0.7) !important;
            border-radius: 12px !important;
            padding: 6px !important;
            gap: 8px !important;
            border: 1px solid rgba(255, 255, 255, 0.08) !important;
            backdrop-filter: blur(12px) !important;
        }

        .stTabs [data-baseweb="tab"] {
            border-radius: 8px !important;
            padding: 8px 18px !important;
            color: #94A3B8 !important;
            font-weight: 600 !important;
            font-size: 14px !important;
            transition: all 0.2s ease !important;
        }

        .stTabs [aria-selected="true"] {
            background: linear-gradient(135deg, rgba(37, 99, 235, 0.28) 0%, rgba(99, 102, 241, 0.28) 100%) !important;
            color: #60A5FA !important;
            border: 1px solid rgba(96, 165, 250, 0.35) !important;
        }

        /* AI Assessment Card */
        .ai-box {
            background: rgba(15, 23, 42, 0.85);
            border: 1px solid rgba(99, 102, 241, 0.3);
            border-left: 5px solid #6366F1;
            padding: 20px;
            border-radius: 12px;
            margin-bottom: 18px;
            box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
        }

        /* Vulhub Priority Card */
        .vulhub-card {
            background: linear-gradient(135deg, rgba(8, 47, 73, 0.85) 0%, rgba(12, 74, 110, 0.7) 100%);
            border: 1px solid #0284C7;
            border-left: 5px solid #38BDF8;
            border-radius: 12px;
            padding: 20px;
            margin-bottom: 18px;
            box-shadow: 0 8px 24px rgba(2, 132, 199, 0.25);
        }

        /* Badges */
        .badge-tag {
            display: inline-block;
            padding: 4px 10px;
            border-radius: 6px;
            font-size: 11px;
            font-weight: 700;
            margin-right: 6px;
            margin-bottom: 6px;
            letter-spacing: 0.5px;
            text-transform: uppercase;
        }
        .badge-vulhub {
            background-color: rgba(14, 165, 233, 0.25);
            color: #38BDF8;
            border: 1px solid #0EA5E9;
            font-weight: 800;
        }
        .badge-edb {
            background-color: rgba(249, 115, 22, 0.25);
            color: #FB923C;
            border: 1px solid #F97316;
        }
        .badge-metasploit {
            background-color: rgba(168, 85, 247, 0.25);
            color: #C084FC;
            border: 1px solid #A855F7;
        }
        .badge-nuclei {
            background-color: rgba(16, 185, 129, 0.25);
            color: #34D399;
            border: 1px solid #10B981;
        }
        .badge-poc {
            background-color: rgba(239, 68, 68, 0.2);
            color: #F87171;
            border: 1px solid #EF4444;
        }
        .badge-vendor {
            background-color: rgba(59, 130, 246, 0.2);
            color: #60A5FA;
            border: 1px solid #3B82F6;
        }
        .badge-info {
            background-color: rgba(100, 116, 139, 0.2);
            color: #94A3B8;
            border: 1px solid #64748B;
        }
        .badge-rapid7 {
            background-color: rgba(244, 63, 94, 0.2);
            color: #FB7185;
            border: 1px solid #F43F5E;
        }
        .badge-writeup {
            background-color: rgba(234, 179, 8, 0.2);
            color: #FACC15;
            border: 1px solid #EAB308;
        }
        .badge-active {
            background-color: rgba(16, 185, 129, 0.25);
            color: #34D399;
            border: 1px solid #10B981;
        }
        .badge-offline {
            background-color: rgba(239, 68, 68, 0.2);
            color: #F87171;
            border: 1px solid #EF4444;
        }
        .badge-repaired {
            background-color: rgba(245, 158, 11, 0.25);
            color: #FBBF24;
            border: 1px solid #F59E0B;
        }
        .docker-status-card {
            background: rgba(15, 23, 42, 0.7);
            border: 1px solid rgba(255, 255, 255, 0.08);
            border-radius: 10px;
            padding: 12px 18px;
            margin-bottom: 16px;
            display: flex;
            align-items: center;
            justify-content: space-between;
        }
        .healing-card {
            background: rgba(30, 27, 75, 0.6);
            border: 1px solid rgba(139, 92, 246, 0.35);
            border-radius: 10px;
            padding: 14px 18px;
            margin-top: 10px;
            margin-bottom: 14px;
        }
        .audit-card {
            background: rgba(6, 78, 59, 0.35);
            border: 1px solid rgba(16, 185, 129, 0.4);
            border-radius: 10px;
            padding: 14px 18px;
            margin-top: 10px;
            margin-bottom: 14px;
        }
        .sandbox-card {
            background: rgba(15, 23, 42, 0.85);
            border: 1px solid rgba(56, 189, 248, 0.28);
            border-radius: 12px;
            padding: 16px 20px;
            margin-bottom: 14px;
            box-shadow: 0 4px 16px rgba(0, 0, 0, 0.25);
        }
        .iso-card {
            background: rgba(24, 24, 27, 0.85);
            border: 1px solid rgba(245, 158, 11, 0.35);
            border-radius: 12px;
            padding: 16px 20px;
            margin-bottom: 14px;
            box-shadow: 0 4px 18px rgba(0, 0, 0, 0.3);
        }
        .badge-ssh {
            background-color: rgba(56, 189, 248, 0.2);
            color: #38BDF8;
            border: 1px solid #38BDF8;
        }
        .badge-memory {
            background-color: rgba(168, 85, 247, 0.2);
            color: #C084FC;
            border: 1px solid #A855F7;
        }
        .badge-iso {
            background-color: rgba(245, 158, 11, 0.2);
            color: #FBBF24;
            border: 1px solid #F59E0B;
        }

        /* Status widgets, expanders, and alerts */
        div[data-testid="stStatusWidget"],
        div[data-testid="stExpander"] {
            background: rgba(15, 23, 42, 0.8) !important;
            border: 1px solid rgba(56, 189, 248, 0.25) !important;
            border-radius: 10px !important;
            color: #F8FAFC !important;
        }

        div[data-testid="stExpander"] summary {
            color: #F8FAFC !important;
            font-weight: 600 !important;
        }

        div[data-testid="stAlert"] {
            border-radius: 10px !important;
            font-weight: 500 !important;
        }
        </style>
    """, unsafe_allow_html=True)
