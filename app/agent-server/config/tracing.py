# https://langfuse.com/integrations/frameworks/agno-agents
import os
from pathlib import Path

import openlit
from langfuse import Langfuse

tracer = Langfuse(
    host=os.environ.get('LANGFUSE_HOST'),
    public_key=os.environ.get('LANGFUSE_PUBLIC_KEY'),
    secret_key=os.environ.get('LANGFUSE_SECRET_KEY'),
    # Environment
    environment=os.environ.get('ENV'),

    # Debug
    debug=True if os.environ.get("LOG_LEVEL") == "local" else False,

    # Block
    blocked_instrumentation_scopes=[
        "opentelemetry.instrumentation.httpx",
        "opentelemetry.instrumentation.requests",
    ]
)

# Verify connection
if tracer.auth_check():
    print("Langfuse client is authenticated and ready!")
else:
    print("Authentication failed. Please check your credentials and host.")

def init_tracing():
    from langfuse import propagate_attributes
    with propagate_attributes(user_id="user123", session_id="sess456"):

        openlit.init(
            tracer=tracer._otel_tracer,
            disable_batch=True,

            # Config
            service_name="agent-server",
            disabled_instrumentors=["requests"],
            pricing_json=str(Path(__file__).parent / "pricing.json")
        )


def init_tracing_1():
    import base64
    import os

    from openinference.instrumentation.agno import AgnoInstrumentor
    from opentelemetry import trace as trace_api
    from opentelemetry.exporter.otlp.proto.http.trace_exporter import \
        OTLPSpanExporter
    from opentelemetry.sdk.trace import TracerProvider
    from opentelemetry.sdk.trace.export import SimpleSpanProcessor

    LANGFUSE_AUTH = base64.b64encode(
        f"{os.getenv('LANGFUSE_PUBLIC_KEY')}:{os.getenv('LANGFUSE_SECRET_KEY')}".encode()
    ).decode()

    os.environ["OTEL_EXPORTER_OTLP_ENDPOINT"]=f"{os.environ.get('LANGFUSE_HOST')}/api/public/otel" # 🏠 Local deployment (>= v3.22.0)

    os.environ["OTEL_EXPORTER_OTLP_HEADERS"] = f"Authorization=Basic {LANGFUSE_AUTH}"


    tracer_provider = TracerProvider()
    tracer_provider.add_span_processor(SimpleSpanProcessor(OTLPSpanExporter()))
    trace_api.set_tracer_provider(tracer_provider=tracer_provider)

    # Start instrumenting agno
    AgnoInstrumentor().instrument()

def init_tracing_2():
    import base64
    import os

    LANGFUSE_AUTH = base64.b64encode(
        f"{os.getenv('LANGFUSE_PUBLIC_KEY')}:{os.getenv('LANGFUSE_SECRET_KEY')}".encode()
    ).decode()
    os.environ["OTEL_EXPORTER_OTLP_ENDPOINT"]=f"{os.environ.get('LANGFUSE_HOST')}/api/public/otel"
    os.environ["OTEL_EXPORTER_OTLP_HEADERS"] = f"Authorization=Basic {LANGFUSE_AUTH}"

    from opentelemetry.exporter.otlp.proto.http.trace_exporter import \
        OTLPSpanExporter  # noqa: E402
    from opentelemetry.sdk.trace import TracerProvider  # noqa: E402
    from opentelemetry.sdk.trace.export import \
        SimpleSpanProcessor  # noqa: E402

    trace_provider = TracerProvider()
    trace_provider.add_span_processor(SimpleSpanProcessor(OTLPSpanExporter()))

    # Sets the global default tracer provider
    from opentelemetry import trace  # noqa: E402

    trace.set_tracer_provider(trace_provider)

    # Creates a tracer from the global tracer provider
    tracer = trace.get_tracer(__name__)

    import openlit  # noqa: E402

    # Initialize OpenLIT instrumentation. The disable_batch flag is set to true to process traces immediately.
    openlit.init(tracer=tracer, disable_batch=True)
