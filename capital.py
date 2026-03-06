from ibm_watsonx_ai import Credentials
from ibm_watsonx_ai.foundation_models import ModelInference
from ibm_watsonx_ai.metanames import GenTextParamsMetaNames

credentials = Credentials(
    url = 'https://us-south.ml.cloud.ibm.com'
)

params = {
    GenTextParamsMetaNames.DECODING_METHOD: "greedy",
	GenTextParamsMetaNames.MAX_NEW_TOKENS: 100
}

# model_id = 'ibm/granite-3-3-8b-instruct'
model_id = 'llama-4-maverick-17b-128e-instruct-fp8'

model = ModelInterence(
    model_id=model_id,
    credentials=credentials,
    params=params,
    project_id='skills-network'
)