from flask import Flask
from flask_restful import Resource,Api

app = Flask(__name__)
api = Api(app)

class Product(Resource):
    def get(self):
        return {
            'products' : ['Ipad pro 14', 'MacBook Pro', 'Remarkable Pro','Ordinateur de bureau']
        }

api.add_resource(Product,'/')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=80, debug=True)