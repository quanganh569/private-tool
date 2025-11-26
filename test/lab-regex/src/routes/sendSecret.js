const express = require('express');
const http = require('axios');
const path = require('path');
const router = express.Router();

router.get('/', function (req, res, next) {
    return res.sendFile(path.resolve('views/sendSecret.html'));
});

router.post('/', function (req, res) {
    URL = req.body.URL;
    let re = /^https?:\/\/.*.cyberjutsu.io/;
    let ok = re.exec(URL);

    if (!ok) {
        res.send('URL không thuộc subdomain của Cyberjutsu.');
    }
    else {
        let secret = "CBJS{FAKE_FLAG}";
        let request = URL + '/?token=' + secret;

        http.get(request, { timeout: 500 }).then(() => {
            return res.send("Bí mật đã được gửi tới URL vừa được nhập");
        }).catch((err) => {
            return res.send("Đã có lỗi xảy ra: " + err);
        })
    }
});

module.exports = router;
