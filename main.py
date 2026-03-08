import cyclopts
import polars as pl

pl.Config.set_tbl_hide_dataframe_shape(True)
pl.Config.set_tbl_hide_column_data_types(True)

app = cyclopts.App(help = "Help string for this demo application")


@app.default()
def main():
    print("Inventory tracker!")

@app.command()
def list_items():
    df = pl.read_csv("inventory.csv")
    print(df)

@app.command()
def add_item(item: str, category: str, amount: int):
    df = pl.read_csv("inventory.csv", schema=pl.Schema({'ID': pl.Int64, 'Item': pl.String, 'Category': pl.String, 'Amount': pl.Int64}))

    if item in df.get_column("Item"):
        if category in df.get_column("Category"):
            df = (df
                .with_columns(
                    Amount = pl.when((pl.col("Item") == item) & (pl.col("Category") == category))
                    .then(pl.col("Amount") + amount)
                    .otherwise(pl.col('Amount'))
                )
            )
            df.write_csv("inventory.csv")
    if item not in df.get_column("Item"):
        id = df.get_column("ID").cast(pl.Int64).max()
        new_row = pl.DataFrame(
            {
                "ID": [id + 1],
                "Item": [item],
                "Category": [category],
                "Amount": [amount]
            }
        )

        df = df.vstack(new_row)
        df.write_csv("inventory.csv")

if __name__ == "__main__":
    app()
