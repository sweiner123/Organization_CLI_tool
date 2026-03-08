import polars as pl

item = "Test_Item"
category = "Test_Category"
amount = 1

df = pl.read_csv("inventory.csv")

print(df.schema)

if item in df.get_column("Item"):
    if category in df.get_column("Category"):
        id = df.filter((pl.col("Item") == item) & (pl.col("Category") == category)).get_column("ID").cast(pl.Int64).item()
        current_amount = df.filter((pl.col("Item") == item) & (pl.col("Category") == category)).get_column("Amount").cast(pl.Int64).item()
        new_amount = current_amount + amount
        df = (df.with_columns(
            Amount = pl.when(pl.col("ID") == id)
                .then(new_amount)
                .otherwise(pl.col('Amount'))
            )
        )
        id = df.get_column("ID").cast(pl.Int64).max()
        print(f"id is {id}")
        print(f"id + 1 is {id + 1}")
        #df.write_csv("inventory.csv")