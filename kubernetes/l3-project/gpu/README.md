# GPU node pool — scheduling explained

TODO (deliverable, written by you): explain how a pod lands on a GPU node and why CPU pods do not.
Cover: the node taint, the toleration, the nodeSelector, the `nvidia.com/gpu` limit, what the device
plugin advertises, and what `kubectl describe pod` shows in kind without a GPU
(`Insufficient nvidia.com/gpu`, Pending).
