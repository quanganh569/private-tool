const express = require('express');
const path = require('path');
const router = express.Router();

/* GET home page. */
router.get('/', function (req, res, next) {
    return res.sendFile(path.resolve('views/index.html'));
});

module.exports = router;
