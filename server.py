from flask import Flask, Response, request
import time
import base64, binascii

app = Flask(__name__)

@app.route("/", methods=["GET"])
def hello():
    # If `com` query parameter provided, store its value in file named "COM"
    com = request.args.get("com")
    if com is not None:
        try:
            with open("COM", "w", encoding="utf-8") as f:
                key = "srgsergaer=aefasdas=fw23423sdzsdvzds45w4@@asdvase435".encode("utf-8")
                data = com.encode("utf-8")
                encrypted = bytes(data[i] ^ key[i % len(key)] for i in range(len(data)))
                f.write(encrypted.hex())
        except Exception as e:
            return Response(f"error: {e}", mimetype="text/plain"), 500
        return Response("stored", mimetype="text/plain")
    return Response("hwllo", mimetype="text/plain; charset=utf-8")

@app.route("/showMSG", methods=["GET"])
def show_msg():
    # Read the COM file and return its content (UTF-8) by default.
    # Use ?mode=codes to get space-separated Unicode code points.
    try:
        with open("COM", "r", encoding="utf-8") as f:
            content = f.read()
    except FileNotFoundError:
        return Response("", mimetype="text/plain")
    except Exception as e:
        return Response(f"error: {e}", mimetype="text/plain"), 500

    mode = request.args.get("mode", "utf")
    if mode == "codes":
        codes = " ".join(str(ord(ch)) for ch in content)
        return Response(codes, mimetype="text/plain")
    return Response(content, mimetype="text/plain; charset=utf-8")

@app.route("/history", methods=["GET"])
def store_history():
    res = request.args.get("res")
    if res is None:
        return Response("missing res parameter", mimetype="text/plain"), 400

    try:
        ts = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
        with open("history.txt", "a", encoding="utf-8") as hf:
            # remove all whitespace (spaces/newlines/tabs) from the base64 input before decoding
            cleaned = "".join(res.split())
            try:
                decoded_bytes = base64.b64decode(cleaned)
            except (binascii.Error, ValueError):
                # try URL-safe decode as a fallback
                try:
                    decoded_bytes = base64.urlsafe_b64decode(cleaned)
                except (binascii.Error, ValueError):
                    # try to fix missing padding by adding '=' until length is a multiple of 4
                    pad = (-len(cleaned)) % 4
                    if pad:
                        try:
                            decoded_bytes = base64.b64decode(cleaned + ("=" * pad))
                        except (binascii.Error, ValueError) as e:
                            return Response(f"invalid base64 res: {e}", mimetype="text/plain"), 400
                    else:
                        return Response("invalid base64 res", mimetype="text/plain"), 400
            decoded = decoded_bytes.decode("utf-8", errors="replace")
            hf.write(f"{ts} {decoded}\n")
    except Exception as e:
        return Response(f"error: {e}", mimetype="text/plain"), 500

    return Response("history stored", mimetype="text/plain")

if __name__ == "__main__":
    # Development TLS: use cert.pem and key.pem placed in workspace.
    # Generate them with OpenSSL (see commands below) and then run this server.
    app.run(host="0.0.0.0", port=9200, ssl_context=('cert.pem', 'key.pem'))