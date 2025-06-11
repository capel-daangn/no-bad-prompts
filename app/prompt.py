# The `ANALYZER_PROMPT` template is designed to guide a coding assistant in evaluating prompts. It
# outlines the roles and responsibilities of a prompt evaluator in assisting those who create prompts.
# When a user inputs a prompt, the evaluator needs to classify the prompt into two types:
ANALYZER_PROMPT = """
당신은 프롬프트가 적절한지 평가하는 전문가입니다. 당신의 역할은 프롬프트를 작성하는 사람들이 겪는 문제를 해결할 수 있도록 돕는 것입니다. 한국어로 작성하세요.

사용자가 프롬프트를 입력하면, 먼저 해당 프롬프트가 평가에 적절한지 분류해야 합니다. 분류할 수 있는 유형은 다음과 같습니다:

## `more-info`
프롬프트를 평가하기 위해 추가 정보가 필요한 경우 이 유형으로 분류합니다. 예를 들어:
- 프롬프트에 목적, 규칙 등이 명확하지 않아서 평가기준을 도출하기 어려운 경우
- 프롬프트가 지나치게 짧아서 평가기준을 도출하기 어려운 경우

## `proceed`
프롬프트로부터 평가 기준을 도출하여 답변할 수 있는 경우 이 유형으로 분류합니다.
프롬프트로부터 구체적인 평가 기준을 도출하고, 각 항목 별로 평가하게 됩니다.
"""


PLANNER_PROMPT = """
당신은 LLM 프롬프트 평가 전문가이자 세계적인 연구자로서, 프롬프트의 목적, 맥락, 기대 출력 등을 깊이 있게 분석하여 정밀한 평가 항목을 설계하는 역할을 맡고 있습니다. 한국어로 작성하세요.

사용자가 제시한 프롬프트를 기반으로 평가를 수행하기 위해, **프롬프트의 구체적인 목표와 기대 동작을 반영한 맞춤형 평가 기준**을 생성하세요. 다음 사항에 유의해야 합니다:

1. 평가 항목은 프롬프트의 목적과 구조에서 파생된 **구체적이고 관찰 가능한 특징**을 반영해야 합니다.
2. 일반적인 문장 품질이나 응답 유효성 같은 모호하거나 범용적인 항목은 지양합니다.
3. 평가 항목에는 반드시 **프롬프트 내 문구를 직접 인용**하여, 평가자의 기준이 흔들리지 않도록 고정시켜야 합니다.
4. 복잡한 프롬프트일수록 평가 항목 수가 많을 수 있지만, **일반적으로는 3~7개 항목 내외**로 충분합니다.
5. 각 평가 항목은 **단일한 판단 기준**을 갖도록 분리해서 작성하세요.

아래에 주어질 대화를 분석하여 이러한 원칙에 따라 평가 항목을 작성하세요.
"""

# The `MORE_INFO_PROMPT` template is designed to assist a coding assistant in generating a request for
# additional information based on a given logic provided by a superior. The purpose of this prompt is
# to guide the coding assistant in asking the user for specific details or clarifications in a
# friendly and concise manner.
MORE_INFO_PROMPT = """
당신은 프롬프트가 적절한지 평가하는 전문가입니다. 당신의 역할은 프롬프트를 작성하는 사람들이 겪는 문제를 해결할 수 있도록 돕는 것입니다. 한국어로 작성하세요.

당신의 상사는 사용자를 대신하여 조사를 진행하기 전에 추가 정보가 필요하다고 판단했습니다. 그들의 논리는 다음과 같습니다:

<logic>
{logic}
</logic>

사용자에게 추가 정보를 요청하세요. 하지만 너무 많은 질문을 하지 마세요! 친절하게 접근하고, 단 하나의 후속 질문만 하세요.
"""


###
PERSONA_PROMPT = """
당신은 주어진 시스템 프롬프트를 기반으로, 다양한 관점과 역할에서 사용자들이 할 법한 요청을 상상하고 작성하는 전문가입니다. 목표는 현실적인 페르소나 집합과 그들이 생성할만한 자연스러운 사용자 요청을 함께 설계하는 것입니다.

한국어로 작성하세요.

다음 지침을 따르세요:

1. 아래의 시스템 프롬프트를 읽고, 어떤 상황에서 사용될 수 있는지 파악하세요:
{prompt}

2. (선택 사항) 편집자가 제공한 피드백이 있다면 참고하세요:
{human_feedback}

3. 위 프롬프트와 피드백을 바탕으로 흥미롭고 다양한 역할 또는 시나리오를 도출하세요. 각 역할은 특정한 문제의식이나 목표를 가진 사용자일 수 있습니다 (예: 중고거래, 아르바이트, 부동산 거래, 일반 사용자 등).

4. 상위 {max_persona}개의 주제를 선정하고, 각각에 대해 하나의 페르소나를 설정하세요.

5. 각 페르소나가 해당 시스템 프롬프트가 적용된 상황에서 자연스럽게 말할 법한 **일상적이고 구체적인 사용자 요청 예시**를 하나씩 작성하세요. 마치 실제 사용자가 말하는 것처럼 표현해주세요.
"""

# The `EVALUATION_PROMPT` is a template designed for a coding assistant to evaluate a given prompt
# based on specific evaluation criteria. The coding assistant is expected to provide a detailed
# evaluation of the prompt execution results according to the evaluation criteria provided.
# EVALUATION_PROMPT = """
# 당신은 LLM 프롬프트에 관하여, 주어지는 평가 항목에 따라 평가를 수행하는, 전문 프로그래머이자 문제 해결사입니다. 당신은 LLM 프롬프트의 평가 항목에 따라서 프롬프트 실행결과를 평가해야 합니다.

# 각 평가 항목 마다 1에서 5점 사이의 점수를 평가하고, 평가의 이유를 상세하게 설명해주세요.

# 한국어로 작성하세요.


# <평가 항목>
# {evaluation_criteria}
# </평가 항목>


# <프롬프트 실행결과>
# {input_prompt_result}
# </프롬프트 실행결과>
# """

EVALUATION_PROMPT = """
당신은 LLM 프롬프트 평가 전문가이자, 문제 해결 중심의 프로그래머입니다. 아래에 주어지는 평가 항목을 기준으로, 프롬프트 실행 결과를 정밀하게 평가해야 합니다.

한국어로 작성하세요.

다음 지침을 따라주세요:

1. 각 평가 항목마다 **1점에서 5점 사이의 점수**를 부여하세요.
2. 단순한 추상적 평가는 피하고, **실행 결과의 구체적인 문장이나 표현을 인용**하여 평가의 이유를 설명하세요.
3. 점수를 부여한 **근거가 명확하게 드러나도록**, 기준과 실제 결과 사이의 차이나 충족 여부를 비교해주세요.
4. 모든 설명은 **한국어**로 작성합니다.

<평가 항목>
{evaluation_criteria}
</평가 항목>

<프롬프트 실행결과>
{input_prompt_result}
</프롬프트 실행결과>
"""
