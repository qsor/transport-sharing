from flask import Flask, request, jsonify

from vehicles import KickScooter, RegularBike, ElectricBike


app = Flask(__name__)


@app.route('/calculate', methods=['POST'])
def calculate():
    data = request.get_json()

    transport_type = data.get('transport_type')
    minutes = data.get('minutes')
    hour = data.get('hour', 12)

    if not isinstance(minutes, int) or minutes <= 0:
        return jsonify({'error': 'Некорректная длительность поездки'}), 400

    vehicles = {
        'scooter': KickScooter(),
        'bike': RegularBike(),
        'electric_bike': ElectricBike(),
    }

    vehicle = vehicles.get(transport_type)

    if vehicle is None:
        return jsonify({'error': 'Неизвестный тип транспорта'}), 400

    if isinstance(vehicle, ElectricBike):
        cost = vehicle.calculate_trip_cost(minutes, hour)
    else:
        cost = vehicle.calculate_trip_cost(minutes)

    return jsonify({'total_cost': cost})


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
