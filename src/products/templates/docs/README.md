# Baby Tools Wordl
This repository describes how to add one or multiple tags to a product.

## Table of Contents

- [Baby-Tools-Wordl](#baby-tools-wordl)
  - [Table of Contents](#table-of-contents)
  - [Prerequisites](#prerequisites)
  - [Quickstart](#quickstart)  
  - [Seeding the application with data](#seeding-the-application-with-data)
  - [Add Tags to the Products](#add-tags-to-the-products)
    - [Add a New Tag Model](#add-a-new-tag-model)
    - [Update Django Template](#update-django-template)
    - [Configure Django Admin](#configure-django-admin)
  - [Database Migration](#database-migration)
  - [Containerization](#containerization)
    - [Build an image](#build-an-image)
    - [Run a container](#run-a-container)

## Prerequisites

In order to seamlessly interact with the repository and the software it contains you need to have following tools preinstalled:

- Python Interpreter
- OCI-Compliant Container Engine (e.g. podman, docker, etc.)
- Editor/IDE of your choice (VSC, PyCharm, etc.)

## Quickstart

In order to quickly get started with the project follow these steps:


1. clone the repository
2. navigate to the repository
3. (optional) create a virtual environment with `python -m venv my-venv`
    1. activate the virtual environment:
        - on Windows run: `my-venv/Scripts/activate`
        - on MacOS/Linux run: `source my-venv/bin/activate`
4. install the project dependencies with `pip install -r requirements.txt`
5. configure required application environment variables
    - `cp example.env .env`
6. go to the `src` directory via `cd src`
7. prepare the database (create and apply migrations)
    1. `python manage.py makemigrations`
    1. `python manage.py migrate`
8. start the application with `python manage.py runserver`
9. verify the application is running by visiting `localhost:8000`
10. (optional) create a superuser by running: `python manage.py createsuperuser`

### Seeding the application with data

This section will guide you through the process of providing an initial seed to the application.

To initially seed the application you can run the management command `seed_db` to fill the database with some categories and testing products.

In order to run that comand go the the directory, where your `manage.py` file is stored and run the following command:

```bash
python manage.py seed_db
```

## Add Tags to the Products

### Add a New Tag model 

Add the new model in models.py 

```
#New model
class Tag(models.Model):
    name = models.CharField(max_length=50, unique=True, null=False, blank=False)
    id = models.AutoField(primary_key=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
```
after that add a relationship with the Product model.

add this line in produts model

``` 
     tags = models.ManyToManyField("Tag", blank=True, related_name="products")
```

### Update Django Template

To display the tags, the product.html file needs to be extended. Use the following code

```
<!-- Products Tags -->
        {% if product.tags.all %}
          <div class="product tags">
            <strong>Product-Tags:</strong>
            {% for tag in product.tags.all %}
              <span class="badge bg-secondary me-1">{{ tag.name }}</span>
            {% endfor %}
          </div>
        {% else %}
            <div class="mb-3 text-muted">No tags available</div>
        {% endif %}
```

### Configure Django Admin

The admin template needs to be extended to allow you to add, edit, and delete tags. Use the following code.
```
@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("name",)
    search_fields = ('name',)
    list_filter = ("name", "created_at")
```

## Database Migration
Use this Command to apply the Database migration

```
python manage.py makemigrations
```

```
python manage.py migrate
```

## Containerization

This section should give a brief overview about the containerization of the django app.

> [!NOTE]
> This guide assumes you are using the docker engine, docker desktop, or anything similar.
> For other tools that are compliant with the OCI spec the commands will be slightly different, but more or less the same.

### Build an image

You can build the container image by running the following command in your terminal:

```bash
# use -t to provide a tag together with the image name
# -> baby-tools-world is the image name, 'local' is the tag
docker build -t baby-tools-world:local .
```

#### Run a container

To start a container based on the image, use the following command in your terminal:

```bash
docker run --rm -it -p 8000:8000 baby-tools-world:local
```

In order to overwrite predefined environment configuration in the app, you can specify an `.env` file by adding the option to the command like below:

```bash
docker run --rm -it -p 8000:8000 --env-file .env baby-tools-world:local
```

