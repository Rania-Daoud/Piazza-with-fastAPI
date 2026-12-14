# Piazza-with-fastAPI
Advanced cloud computing course work

### Intro
This project aims to provide different APIs to implement a fully functioning communication platform
The original Platform “Piazza” is a platform for instructors and Students where they can post questions, answers, and collaborate to edit responses to these questions and to also endorse student answers and in this project we are providing a similar functionality.

### to run this project
* clone this repo
* run `python -c "import secrets; print(secrets.token_hex(32))"` to get a JWT_SECRET
* in your .env file add `JWT_SECRET=<JWT_SECRET>`
* run pip `install -r requirements.txt` (it's highly recommended to run this from inside a contained environment)
* run `uvicorn main:app --reload` to start the app
* visit http://127.0.0.1:8000/docs#/default to see and test different APIs
* run python -m pytest -q -s  to run all uni tests

### to run different APIs
* we need to make sure JWT token is added to headers successfully otherwise all post requests with fail auth
* after resistering and logging in successfully you should receive a token_accees
* in http://127.0.0.1:8000/docs#/default click authorise and add the token, with no quotation marks or any other fields or string
* the token should be valud for 30m after that you will need to re-login, but no need to re-register.

### to run in docker
#### Create the Docker repository
* Go to Artifact Registry → Repositories, click Create repository and follow instructions and click create 
* afterwards you should see your repository appears in the list

#### Create a GKE Standard cluster
* Open Kubernetes Engine → Clusters and click Create. and again follow instructions
* click Create and Wait for the cluster's status to show a green check mark

#### Connect to GKE Standard cluster
* In cluster's row, open ⋮ → Connect and click Run in Cloud Shell and run the command shown.
* after confirming connection is successfull run `kubectl config set-context --current --namespace=default`

#### Build and deploy FastAPI
* from the terminal run `git clone https://github.com/Rania-Daoud/Piazza-with-fastAPI.git`
* set variable values for PROJECT_ID, REGION and IMAGE_BASE
* run `gcloud builds submit PWD  --project="PROJECT_ID" --region="$REGION" --config=containers/cloudbuild.yaml`
* run `kubectl apply -f containers/k8s/`
* run `kubectl rollout status deployment/fastapi --timeout=10m`
* run `kubectl get pods -l app=fastapi`
* run `kubectl get service fastapi`
* you might need to run `kubectl set env deployment/fastapi JWT_SECRET="<JWT_SECRET>" -n default` (see above steps on how to get the JWT_SECRET)

#### Test the API in your browser
* run `kubectl port-forward service/fastapi 8080:80`
* click `Web Preview → Preview on port 8080.` and now you can successfully see the app
