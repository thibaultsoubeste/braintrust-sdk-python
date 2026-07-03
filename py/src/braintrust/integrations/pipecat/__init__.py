"""Braintrust integration for Pipecat AI."""

from braintrust.logger import NOOP_SPAN, current_span, init_logger

from .integration import PipecatIntegration
from .patchers import set_default_observer_options, wrap_pipeline_worker
from .tracing import BraintrustPipecatObserver


__all__ = [
    "BraintrustPipecatObserver",
    "PipecatIntegration",
    "setup_pipecat",
    "wrap_pipeline_worker",
]


def setup_pipecat(
    api_key: str | None = None,
    project_id: str | None = None,
    project_name: str | None = None,
    *,
    capture_audio: bool = False,
    trace_turns: bool = True,
) -> bool:
    """Set up Braintrust tracing for Pipecat ``PipelineWorker`` instances.

    The setup hook patches ``PipelineWorker.__init__`` so newly constructed
    workers receive a ``BraintrustPipecatObserver`` unless one was already
    provided explicitly. Pass ``capture_audio=True`` to attach captured user
    and TTS audio to the emitted Pipecat spans.
    """
    set_default_observer_options(capture_audio=capture_audio, trace_turns=trace_turns)

    span = current_span()
    if span == NOOP_SPAN:
        init_logger(project=project_name, api_key=api_key, project_id=project_id)

    return PipecatIntegration.setup()
