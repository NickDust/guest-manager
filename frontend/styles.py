TEXT_COLOR = "#d8b76c"
PRIMARY_BG = "rgb(156, 61, 84)"

CSS = f"""
<style>

.stTextInput > div > div > input {{
    background-color: {PRIMARY_BG};
    color: {TEXT_COLOR};
    border: 1px solid {TEXT_COLOR};
    border-radius: 8px;
    padding: 10px;
}}
.stTextInput > div > div > input::placeholder {{
    color: #c5a977;
    opacity: 1;
}}

.stDateInput > div > div > input {{
    background-color: {PRIMARY_BG};
    color: {TEXT_COLOR};
    border: 1px solid {TEXT_COLOR} !important;
    border-radius: 8px;
    padding: 10px;
}}
.stDateInput svg {{
    color: {TEXT_COLOR} !important;
}}
.stDateInput div[role="dialog"] {{
    background-color: {PRIMARY_BG} !important;
    color: {TEXT_COLOR} !important;
    border: 1px solid {TEXT_COLOR} !important;
}}
.stDateInput div[role="dialog"] td {{
    background-color: {PRIMARY_BG} !important;
    color: {TEXT_COLOR} !important;
}}
.stDateInput div[role="dialog"] td:hover {{
    background-color: #7a1a3d !important;
    cursor: pointer;
}}

.stTimeInput > div > div > input {{
    background-color: {PRIMARY_BG};
    color: {TEXT_COLOR};
    border: 1px solid {TEXT_COLOR};
    border-radius: 8px;
    padding: 10px;
}}
.stTimeInput svg {{
    color: {TEXT_COLOR} !important;
}}

</style>
"""

def load_css():
    return CSS
