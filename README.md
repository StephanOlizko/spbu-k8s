# FastAPI бэкенд и фронтенд в Kubernetes (Minikube)

Этот репозиторий содержит минимальные сервисы на FastAPI — бэкенд и фронтенд — и манифесты Kubernetes для их развёртывания. Фронтенд отдаёт простую HTML‑страницу, а Ingress делает приложение доступным извне кластера.

Структура:

- backend/ — бэкенд FastAPI (порт 5000), эндпоинты: `/api/random?a=&b=`, `/health`
- frontend/ — фронтенд FastAPI (порт 8080), отдаёт UI и `/health`
- k8s/ — манифесты Kubernetes (Deployments, Services, Namespace, Ingress)

Эндпоинты (через Ingress):

- UI фронтенда: `GET /` — простая страница с двумя полями и кнопкой
- API бэкенда: `GET /api/random?a=<int>&b=<int>` — возвращает `{ "value": N, "min": a, "max": b }`
- Health: `GET /health` — для обоих сервисов

Требования:

- Установленный и запущенный Minikube
- kubectl настроен на кластер minikube
- Docker

Шаги по сборке и деплою с использованием Docker демона Minikube:

1. Запустите minikube:

   minikube start

2. Переключитесь на Docker демон Minikube, чтобы собранные образы были доступны в кластере:

   eval $(minikube -p minikube docker-env)

3. Соберите образ бэкенда:

   docker build -t spbu_backend:latest ./backend
   (или docker pull ghcr.io/stephanolizko/spbu_backend:latest)

4. Соберите образ фронтенда:

   docker build -t spbu_frontend:latest ./frontend
   (или docker pull ghcr.io/stephanolizko/spbu_frontend:latest)

5. Создайте namespace и примените манифесты Kubernetes:

   # сначала создаём namespace
   kubectl apply -f k8s/namespace.yaml

   # затем применяем остальные манифесты в этот namespace
   kubectl apply -f k8s/ -n spbu

6. Проверяем Pods и Services в namespace `spbu`:

   kubectl get pods -n spbu
   kubectl get svc -n spbu

7. Включим Ingress в minikube:

   minikube addons enable ingress

8. Доступ через Ingress:

   curl "http://$(minikube ip)/"
   curl "http://$(minikube ip)/api/random?a=1&b=10"

Альтернатива: port-forward 

   # посмотрите имя сервиса контроллера
   kubectl -n ingress-nginx get svc

   # проброс порта 8080 -> 80 контроллера ingress-nginx
   kubectl -n ingress-nginx port-forward svc/ingress-nginx-controller 8080:80

Открывайте в браузере:

- http://localhost:8080/
- http://localhost:8080/api/random?a=1&b=10


9. Очистка (Cleanup):

   kubectl delete -f k8s/

