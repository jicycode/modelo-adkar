"""
Script para generar archivo Excel desde datos TSV
"""
import pandas as pd
import os


def create_excel_template():
    """Crea un archivo Excel con los datos de empleados"""
    
    # Leer TSV
    tsv_file = 'datos_empleados.tsv'
    excel_file = 'datos_empleados.xlsx'
    
    if os.path.exists(tsv_file):
        try:
            # Leer TSV
            df = pd.read_csv(tsv_file, sep='\t')
            
            # Guardar como Excel
            df.to_excel(excel_file, index=False, sheet_name='Empleados')
            
            print(f"✓ Archivo Excel creado: {excel_file}")
            print(f"  Total de empleados: {len(df)}")
            print("\nColumnas:")
            for col in df.columns:
                print(f"  - {col}")
            
        except Exception as e:
            print(f"❌ Error al crear Excel: {e}")
    else:
        print(f"❌ No encontrado: {tsv_file}")


if __name__ == "__main__":
    create_excel_template()
