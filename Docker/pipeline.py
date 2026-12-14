import apache_beam as beam
from apache_beam.options.pipeline_options import PipelineOptions


def run():
    pipeline_options = PipelineOptions()

    with beam.Pipeline(options=pipeline_options) as p:
        (
            p
            | "Create data" >> beam.Create(["hello", "world", "from", "dataflow"])
            | "Uppercase" >> beam.Map(lambda x: x.upper())
            | "Print" >> beam.Map(print)
        )


if __name__ == "__main__":
    run()