import os
# Force CPU device placement for TensorFlow to avoid MPS crashes on macOS
os.environ.setdefault("CUDA_VISIBLE_DEVICES", "-1")
os.environ.setdefault("TF_CPP_MIN_LOG_LEVEL", "3")

import logging
import threading

logger = logging.getLogger(__name__)

# Global embedder instance
_embedder = None
_embedder_lock = threading.Lock()

def get_embedder():
    global _embedder
    if _embedder is None:
        with _embedder_lock:
            if _embedder is None:
                logger.info("Initializing FaceNet model (keras-facenet)...")
                try:
                    import tensorflow as tf
                    try:
                        tf.config.set_visible_devices([], 'GPU')
                    except Exception:
                        pass
                    # pyrefly: ignore [missing-import]
                    from keras_facenet import FaceNet
                    from config import Config
                    model_cache = os.path.join(Config.BASE_DIR, 'models', 'facenet')
                    _embedder = FaceNet(cache_folder=model_cache)
                    logger.info(f"FaceNet model initialized successfully from local path: {model_cache}")
                except Exception as e:
                    logger.error(f"Error loading FaceNet model: {e}")
                    raise e
    return _embedder
