import polars as pl
import pathlib

df = pl.DataFrame(
    {
        "ID": [0],
        "Item": ["Test_Item"],
        "Category": ["Test_Category"],
        "Amount": [0]
    }
)

path: pathlib.Path = "inventory.csv"
df.write_csv(path, separator=',')