import os
from openpyxl import load_workbook
from openpyxl.styles import PatternFill
from openpyxl.utils import get_column_letter
import pandas as pd
import batchPlotterv2 as bp


# Data Exctraction
def ms_converter(seconds):
    converted_time = seconds * 1000
    return converted_time
def get_times(abf):
    times = []
    for t in abf.sweepTimesSec:
        times.append(ms_converter(t))
    return times        
def dict_builder(filename, sweep, time, current):
    data = {
        "Filename": filename,
        "Sweep #": sweep,
        "Time (ms)": time,
        "Current (pA)": current
    }
    return data
def data_to_dataframe(data):
    df = pd.DataFrame(data)
    return df
# Analysis Sheet Setup
DATA_BLOCK_WIDTH = 4
TEMPLATE_WIDTH = 1
SPACER = 2

BLOCK_SPACING = DATA_BLOCK_WIDTH + SPACER + TEMPLATE_WIDTH

TEMPLATE_HEIGHT = 13



def excel_colors():
    excel_colors = ['919e9c', '0ee3ff', '00FF00', 'd8ee11', 'e47c1a', '92943f', 'eb17a4']
    return excel_colors
        
def next_start_column(path, sheet, block_width=BLOCK_SPACING):
    if not os.path.exists(path):
        return 0 #(in the context of openpyxl, "return 0" means point at the very first column)
    wb = load_workbook(path, read_only=False)
    if sheet not in wb.sheetnames:
        return 0
    ws = wb[sheet]
    header_row = TEMPLATE_HEIGHT + 1
    col = 0
    while ws.cell(row=header_row, column=col + 1).value is not None:
        col+= block_width
    return col

def append_block(df: pd.DataFrame, out_path: str, condition: str):
    file_exists = os.path.exists(out_path)
    if not file_exists:
        with pd.ExcelWriter(out_path, engine="openpyxl", mode="w") as writer:
            df.to_excel(writer, sheet_name=condition, startrow=TEMPLATE_HEIGHT, startcol=0, index=False)
        return
    wb = load_workbook(out_path)
    start_col = 0 if condition not in wb.sheetnames else next_start_column(out_path, condition, block_width=BLOCK_SPACING)
    with pd.ExcelWriter(out_path, engine="openpyxl", mode="a", if_sheet_exists="overlay") as writer:
        df.to_excel(writer, sheet_name=condition, startrow=TEMPLATE_HEIGHT, startcol=start_col, index=False)


def find_sweep_column(ws, abfID, row):
    for cell in ws[row]:
        if cell.value == abfID:
            target_column = cell.column + 1
            target_column_letter = get_column_letter(target_column)
            print(f"Coloring {abfID}:")
            print(f"Sweep Column found at column {target_column_letter} ")
            return target_column_letter
    raise ValueError(f"'{abfID}' not found in row {row}")    

def color_sweep_column(ws, abf, colors):
    colored_cell_counter = 0
    valve_info = bp.valve_events(abf)
    sweep_column = find_sweep_column(ws, abf.abfID, (TEMPLATE_HEIGHT + 2))
    for cell in ws[sweep_column]:
         for start, end, valve in valve_info:
             if cell.value in range(start, end + 1):
                 fill_color = colors[valve % len(colors)]
                 cell.fill = PatternFill(start_color=fill_color, end_color=fill_color, fill_type="solid")  
                 colored_cell_counter += 1
    print(f"{colored_cell_counter} cells colored")                       
    


def recording_already_there(path, sheet, abfID, block_width=BLOCK_SPACING):
    if not os.path.exists(path):
        return False
    wb = load_workbook(path, read_only=False)
    if sheet not in wb.sheetnames:
        return False
    ws = wb[sheet]
    header_row = TEMPLATE_HEIGHT + 1
    data_row = header_row + 1
    col = 1
    while ws.cell(row=header_row, column=col).value is not None:
        block_filename = ws.cell(row=data_row, column=col).value
        if block_filename == abfID:
            wb.close()
            return True
        col += block_width
    wb.close()
    return False
        
                   
# Main 
def main():
    KIR_SOURCE = r"C:\Users\joego\Desktop\Kir recordings for quantification"
    KIR_DESTINATION = r"C:\Users\joego\Desktop\Kir4.1 Analysis"
    
    KLS_SOURCE = r"C:\Users\joego\Desktop\KLS DATA"
    KLS_DESTINATION = r"C:\Users\joego\Desktop\G154C for Paul's conference"
    
    NCATS_SOURCE = r"C:\Users\joego\Desktop\NCATS DOSE-RESPONSE DATA"
    NCATS_DESTINATION = r"C:\Users\joego\Desktop\ncats analysis"

    
    project_folder = KLS_SOURCE
    save_folder = KLS_DESTINATION
    
    for mutant in os.listdir(project_folder): # eg R46STOP
        mutant_path = os.path.join(project_folder, mutant)
        if not os.path.isdir(mutant_path):
            continue
        sheet_path = os.path.join(save_folder, f"{mutant}.xlsx")
        for condition in os.listdir(mutant_path): # eg R46 200 ng
            condition_folder = os.path.join(mutant_path, condition)
            if not os.path.isdir(condition_folder):
                continue
            print(f"Processing: {condition}")
            abfs = bp.get_abfs(condition_folder)
            for abf in abfs:
                sweeps = bp.sweep_numbers(abf)
                currents = bp.current_calculator(0.0097, 0.01346, abf)
                times = get_times(abf)
                data = dict_builder(abf.abfID, sweeps, times, currents)
                dataFrame = data_to_dataframe(data)
                colors = excel_colors()
                if recording_already_there(sheet_path, condition, abf.abfID) == False:
                    append_block(dataFrame, sheet_path, condition)
                    wb = load_workbook(sheet_path)
                    ws = wb[condition]
                    color_sweep_column(ws, abf, colors)
                    wb.save(sheet_path)
                    wb.close()
          
if __name__ == "__main__":
    main()
        

        
        
        
        
    
