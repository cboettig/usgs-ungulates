library(dplyr)
library(duckdbfs)

df <- open_dataset("https://minio.carlboettiger.info/public-movement/usgs_ungulates_all.parquet")
df |> mutate(geom_type = ST_GeometryType(geometry)) |> count(geom_type)

df |>
 mutate(geom_type = ST_GeometryType(geometry)) |>
 filter(geom_type == "LINESTRING") |>
 mutate(length = st_length(geometry))


