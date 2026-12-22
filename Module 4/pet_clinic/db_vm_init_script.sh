
id -u "${DB_USER}"
if [ $? == 1  ]; then
    useradd "${DB_USER}"
fi

which mysql
if [ $? == 1 ]; then
  sudo apt-get install -y mysql-server
fi

# only user from predefined ip is allowed to connect
mysql -e "
    CREATE DATABASE IF NOT EXISTS \`${DB_NAME}\`
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

    CREATE USER IF NOT EXISTS '${DB_USER}'@'${DB_IP}' IDENTIFIED BY '${DB_PASS}';
    GRANT ALL PRIVILEGES ON \`${DB_NAME}\`.* TO '${DB_USER}'@'${DB_IP}';
    FLUSH PRIVILEGES;
  "
sudo systemctl stop mysql
# only listening to local ip connections
sudo sed -i.bak "s/127.0.0.1/${DB_IP}/g" /etc/mysql/mysql.conf.d/mysqld.cnf
sudo systemctl start mysql
