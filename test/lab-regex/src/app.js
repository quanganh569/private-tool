const express = require('express');
const morgan = require('morgan');

const PORT = 8080;

var app = express();

app.use(express.json());
app.use(express.urlencoded({ extended: true }));
app.use(express.static(__dirname + '/public'));
app.use(morgan('dev'));

var indexRouter = require('./routes/index');
var sendSecretRouter = require('./routes/sendSecret');

app.use('/', indexRouter);
app.use('/sendSecret', sendSecretRouter);

app.listen(PORT, () => {
    console.log(`[+] Running on port ${PORT}, root: "${__dirname}"`);
});