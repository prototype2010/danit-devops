# check user exist
id -u "${APP_USER}"

#create user if required
if [ $? == 1 ]; then
  sudo useradd -s /bin/bash "${APP_USER}"
  mkhomedir_helper "${APP_USER}"
  echo "${APP_USER}:${APP_USER_PASS}" | sudo chpasswd
fi

# check git exist
which git

# install git if required
if [ $? == 1 ]; then
  sudo apt install git
fi

# make apps folder
if [ ! -d "/home/${APP_USER}/apps" ]; then
  sudo mkdir "/home/${APP_USER}/apps"
fi

# create ssh folder
if [ ! -d "/home/${APP_USER}/.ssh" ]; then
  sudo mkdir "/home/${APP_USER}/.ssh"
fi

# copy public ssh key
if [ ! -f "/home/${APP_USER}/.ssh/id_rsa.pub" ]; then
  touch "/home/${APP_USER}/.ssh/id_rsa.pub"
  echo "${PUBLIC_SSH_KEY}" > "/home/${APP_USER}/.ssh/id_rsa.pub"
fi

# copy private ssh key
if [ ! -f "/home/${APP_USER}/.ssh/id_rsa" ]; then
  touch "/home/${APP_USER}/.ssh/id_rsa"
  echo "${PRIVATE_SSH_KEY}" > "/home/${APP_USER}/.ssh/id_rsa"
fi

# add gitlab to known hosts or else you won't be able to avoid confirmation on first connect
if [ ! -f "/home/${APP_USER}/.ssh/known_hosts" ]; then
  touch "/home/${APP_USER}/.ssh/known_hosts"
  ssh-keyscan -t ed25519 gitlab.com >> "/home/${APP_USER}/.ssh/known_hosts"
  echo "${PRIVATE_SSH_KEY}" > "/home/${APP_USER}/.ssh/id_rsa"
fi

# transfer ownership to user
sudo chown -R "${APP_USER}:${APP_USER}" "/home/${APP_USER}/.ssh"
sudo chown -R "${APP_USER}:${APP_USER}" "/home/${APP_USER}/apps"
sudo chmod 600 "/home/${APP_USER}/.ssh/id_rsa"


APP_PATH="/home/${APP_USER}/apps/${PROJECT_DIR}"

# clone or update app
if [ ! -d "${APP_PATH}/.git" ]; then
  sudo runuser -u "${APP_USER}" -- bash -c "git clone ${GIT_URL} ${APP_PATH}"
else
  sudo runuser -u "${APP_USER}" -- bash -c "git -C ${APP_PATH} fetch --all --prune"
  sudo runuser -u  "${APP_USER}" -- bash -c  "git -C ${APP_PATH} pull --ff-only"
fi

# go to app directory
cd "${APP_PATH}/forStep1/PetClinic"
#

which java
if [ $? == 1 ]; then
  sudo apt update && sudo sudo apt install -y default-jdk
fi

sudo chmod 744 mvnw
# download all dependencies
sudo runuser -u "${APP_USER}" -- bash -c "./mvnw dependency:go-offline"
# tests
sudo runuser -u "${APP_USER}" -- bash -c "./mvnw test"
# build jar
sudo runuser -u "${APP_USER}" -- bash -c "./mvnw package"

# define env variables
export DB_HOST=$DB_VM_IP
export DB_NAME=$DB_NAME
export DB_USER=$DB_USER
export DB_PASS=$DB_PASS
export DB_PORT=$DB_PORT

# launch app
java -jar target/*.jar





