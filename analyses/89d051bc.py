"""89d051bc: recorder skew removed; lagged_U of one brain against a null that randomises only left-right phase."""
DATA = [
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S021/S021R02.edf", "cbb27fbbb61a98a9e7edd1f0aefdc5a94d964eea0ca16fe3b752aba6b38ec399"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S022/S022R02.edf", "1e302df13c28a0cf311c54b205a42155198f2c580e2d3d4e00f6ac66dd5436e1"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S023/S023R02.edf", "e75a898d302ec8aae307d84835922dae6c298607e9a09a95fbaa9d90452831ec"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S024/S024R02.edf", "23634177bf16de6e243a1c7f0902043ccef5befca66b0504950cd45e08cc6e6f"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S025/S025R02.edf", "a7a4ad734563e92b931f990bcfad62a6d03daaa273c7a4b9f039c3030c1536d7"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S026/S026R02.edf", "462ce4f1335dcfc319fa4d706b6a23467512366055f0e3283a836a0232891cbb"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S027/S027R02.edf", "c0ef16b97e2fff2692e400825728ca3c102b359634ac34a08fd2307f14b05d96"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S028/S028R02.edf", "3663ccafe904bbf31e929a7999a03e8c387aa645b5a90c8d11b0a8bf751f3d7d"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S029/S029R02.edf", "7eff9783f20f4d3521ae877f26d7b2c87c609a920e16d12e5479072c2cb65671"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S030/S030R02.edf", "0527816f344412f459589c2e29a24f87f956c5ed63328755ef06151c96d1ea0e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S031/S031R02.edf", "e1f18d1810f486b34075e9b2ba9f028e303b5f548c2477d1340ed4ce0f578bf6"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S032/S032R02.edf", "2cf498af92415c18090d52e96ca5977a63ba2041368dd87df761f037f41ce526"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S033/S033R02.edf", "9a4872573c4ba67267f49d8c2d286776792fdbfe76dbd10c696950cdb34f6e90"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S034/S034R02.edf", "5a59bca545dfc4fcafeb49a9c11bace3a0c91029c941c9f2a46fef9904681514"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S035/S035R02.edf", "877f3cbaee32e10af7a724be0d709a3a9dc4121a4068b7e4ae418300830990c9"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S036/S036R02.edf", "0dcc07f8b1362772a26db20e0e8ce9426c463973741bf6ef0079f897771ded0c"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S037/S037R02.edf", "9d4da39ddfef739b7a2b0b4fc6e9a748cce3c227c665f6a05fcc8a7da91feb9f"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S038/S038R02.edf", "7af50c7caa2b873015cabd726bc47ac5dc57de2ae61d151e278dd2613aca3681"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S039/S039R02.edf", "e54936d509c572066383ae4250e28f41e9990bad464c26eaa10e248667464483"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S040/S040R02.edf", "3f9cb083e7c2677528a1f4d23243a062c3ea3498fde899803ae752fd29f9c2db"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S041/S041R02.edf", "3c67750762b3ccdc5d76f81e13bd10b996a7d7f6b7a3de4f16985a21484d08d0"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S042/S042R02.edf", "34bdf9da7d2a4845db721022179717d6ab5b9e7acb47e2c8f96be20a4c6fc30f"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S043/S043R02.edf", "51f6d82c5ce4c53a4bc5477d3fa8decd78cc6e3656209b8324df9be0030f27b2"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S044/S044R02.edf", "52dd4f7c19b57e0f61aef7db45993dd60678657045b7541e390defb5602724f4"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S045/S045R02.edf", "91c60dc17ea3b0c8a636b727f5d2caa9d84d6813bbc2a63b40a80d6186e8b75a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S046/S046R02.edf", "73f41c42ba32cc7acb2d2312bd33308378310e3a4be74490589b95e91fb64d45"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S047/S047R02.edf", "bf7069f688dd19df47c0f9f9b0fcdd6c01fba48a170d5c0dae8551abec383388"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S048/S048R02.edf", "dba6cfa10d8bf65a0ecf681c3d1f7112bfc96e50eaa9c2782a52dc90fb81ef00"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S049/S049R02.edf", "1a717c22907a799d191aa1e34b4702d5429359f0d10419ae64aa3baf6d4a9241"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S050/S050R02.edf", "e4d2e4444e5dd830417f8729a549daba168d49e2f2db6467f44aa75ab9554474"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S051/S051R02.edf", "e4d456647129cdfb07b277b2c9a2c761d2e6fe92ff273bd6a15456aa5118b4c9"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S052/S052R02.edf", "2ca319811ed895cb132183e3fdcbae6e493bad2759c806833a234c0e7d65fb7e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S053/S053R02.edf", "e9a60f7a8aea15a1093cfbbd58e2f4cedcbd4ca1fab1fdbaf272386cf87b4bbd"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S054/S054R02.edf", "55442382a62972894ca7ffcb353b8aa4048043d805da35fff567ad37b47a85e8"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S055/S055R02.edf", "e872c1d3f02e88cd7c040953e4693c851899a0e3020e85aec1373db26cb1503b"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S056/S056R02.edf", "061c293fe7d9d36359e77b59c26693809fdf02a4629fee46e9c857b98aa9ad47"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S057/S057R02.edf", "e38e0435c54470b41f2c2fde3685d58dddaa127e989474eb30955a5d14009969"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S058/S058R02.edf", "1ccaa3ea370002190f9d69c0f799c2e061050388e12ff37acd8d69e09f34d5d8"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S059/S059R02.edf", "0135175166b23559b8ff05f4e3a4fa0ba0fa24a65b411e0bc1e20dfda9d89074"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S060/S060R02.edf", "597c676b123c5e834048a91035349ce2f72116eef1b80c64602587def6354ad5"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S061/S061R02.edf", "e6c090a982e016f10248e16123afd230f8725c5a8bfd56774cb659e94efc3783"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S062/S062R02.edf", "5ce5b78bebf8a5e7cb5ed88064f0ef25f3c7cea58ffbf791453d5aa2fbdad831"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S063/S063R02.edf", "5611a5b628d656e04f3c11c64c3d9da543098757ccff5ee6b41b8b069c3aa682"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S064/S064R02.edf", "ba4aac54d62892710166b5038da3485a1158d1e03cca99fa9710922623a35bd6"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S065/S065R02.edf", "8b33a98df8b418688cc3e5fdcc931c78fc616f6a2f82bf3c166455715b3a9ed1"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S066/S066R02.edf", "6ac66d3775bf65c163f944648a5a608248071ae401b45acfa7adca1fe98bd23e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S067/S067R02.edf", "814eb9ee675c39178536aec7223f88869ce3dc0a02592fc422995bf8c9a8f192"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S068/S068R02.edf", "b8207c54c2f123032ba589c1d69ebe39503cbd4f539e96935da842fdf9dcfd4d"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S069/S069R02.edf", "10456a512b499a18be5cd9d8e6835ad45ab8666db79e25470b7785b062e43e85"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S070/S070R02.edf", "26e7f3e389e357fe2070157a1d4fa0f504cb8e9cefbfcbb2f1cc5997e71a0e7c"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S071/S071R02.edf", "d2ba66c8ec637b4fc6304b0562cbce0874ed0faea3464a72221840390717d7d6"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S072/S072R02.edf", "4d9044d0e5c9c0d71becc31e5f5c1eb5739303905c4523566bf63de7497ff5a4"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S073/S073R02.edf", "843e65b4b436dbd13649e680c90c807d033bb15de8e80e167dcec74335c5db60"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S074/S074R02.edf", "0135aacd143f05dcde96a748fb925d60823187e0b4a910051d81c91a85b72bed"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S075/S075R02.edf", "712ea0f0fd69d3b108cde439012068e81b4cae645d170a93d52c1ead4dd45877"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S076/S076R02.edf", "092bbc018ef8bbfe21ff2ebf10e9587c00a1836a922c391e632b829e38aef05a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S077/S077R02.edf", "164a6d74ebbd56ec2f8a4cc182ff49b6e41b01796d76ee0d3f245e03a6d4675f"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S078/S078R02.edf", "3201f4cdd5585a66c882504f15b3427187c78effd66d16976e178ec396abd878"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S079/S079R02.edf", "1a43e3f707804eaeec05bda7513e811ada8701131b93650de93131e2e1befb88"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S080/S080R02.edf", "d4bca47e46e37452771dd39b66a98cffaff0bf9235a8c03efbe3c8edac3d3978"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S081/S081R02.edf", "feca30506294768d8b87d959f757ea1c95e17dd5749627a6d7cb4488b314e230"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S082/S082R02.edf", "5a60133110089cd88b358a949f2e1d584fa14f90ff4c4016554f4e3a827aed5c"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S083/S083R02.edf", "27108699388b469a3d7c75e75d9156b168715f9cfec764c11ea45d8b188dab1d"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S084/S084R02.edf", "eba216592aa8b26c390fe02a33773d9d007cd7b9cd886b18fc9250b649d7e4fa"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S085/S085R02.edf", "a89c675ea2e6e0211aaea83cc2fe0d154bb1984c1ed836868f283f0f61b6c943"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S086/S086R02.edf", "4a9237d42c10627cb84d023b5b7056000f3575ee82c10918e4cee3960f27e0e8"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S087/S087R02.edf", "869950862ef4df60bc0a4dde3316a8db3780262e29e65a1fd4d98ab20c9859f4"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S089/S089R02.edf", "44c5016ee50908df260c8adb6d195c44824787637b2537ee823efcabbc8cfac6"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S090/S090R02.edf", "19877620e881df6cf52aa25b6383dd55d9097e4425b16b9451f99d68a67c51f7"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S091/S091R02.edf", "a7a4ae35661c7ca877f353762e1717f6441dea1fa345fc8e4908381197cd25aa"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S093/S093R02.edf", "35ccae312fc9b7a87d3b485bd8cd0721c579d722a78e5e0802d2ba65f07a2e66"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S094/S094R02.edf", "5f08c5aaf8e21015ae6fce4a8f8e6e6e658df662e393ec77fc75689bb0a94c63"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S095/S095R02.edf", "1b71278872c1d079892ce8593c714b5dfe0d8a8f17c0133db8ad0bb4eff7cadf"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S096/S096R02.edf", "2a8c6c0c88ba142d17c19c902dce4befd1a2cc497bd43e112c14bfeee792ee18"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S097/S097R02.edf", "1b138117c090c2041b27984970a5f0a568b5a95b2235c29cd4189c28365b3d21"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S098/S098R02.edf", "2d710c6eac0d9bf911512a5cd3ef10f168592af7b2d4f76aa7378c77a9b83bb5"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S099/S099R02.edf", "ee86fd6058f1996d9535938c1cd6eea923ce7dd06774bad24ec342c0a1c1a2af"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S101/S101R02.edf", "0b999b572a22c300088a4d0f7288a9adc7d09c554a8216b1231124a73468dfee"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S102/S102R02.edf", "dedc3e5421cfd02d5505738c92bfe77ad7afc5478cc5c63f1ee07598a66af255"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S103/S103R02.edf", "62217247b15b987831cddf456d3e45904d06d470926e6df2e4ae8e4c23b1b08e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S104/S104R02.edf", "02b55d7a4f3e38a37ae12acc81cbf1f9c6f40ececb6290fca2a902c19ce6b180"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S105/S105R02.edf", "8816d8070f58a9ddee89d1d6f9923c9df3d73707a0a204953a128b6c357d237c"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S106/S106R02.edf", "fec905ea2aa23a83ee57ec8cfa2dc7babdb169a3ddc3d71623f350ff4a54b340"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S107/S107R02.edf", "ee27e5b4641392d705cb7ebf76cc42355edd23aabff64aa34495e5cbe9436d79"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S108/S108R02.edf", "2e117bc915d3720afd714e82f1769b0f8a1f040e39ba735fd1c3d2f0e704301a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S109/S109R02.edf", "006fc0cfb18c2084a453578484b2252b6c1dbe5608d73e20717a39b557a1d429"),
]
import json, math, random
from array import array
from pathlib import Path
from statistics import fmean, median, quantiles, variance


def read_edf(path):
    b = Path(path).read_bytes()
    ns, nrec = int(b[252:256]), int(b[236:244])
    pos, f = 256, {}
    for name, w in [("label", 16), ("trans", 80), ("dim", 8), ("pmin", 8), ("pmax", 8),
                    ("dmin", 8), ("dmax", 8), ("filt", 80), ("n", 8)]:
        f[name] = [b[pos + i * w:pos + (i + 1) * w].decode("latin1").strip() for i in range(ns)]
        pos += w * ns
    n = [int(x) for x in f["n"]]
    raw = array("h", b[int(b[184:192]):][:2 * nrec * sum(n)])      # little-endian host
    fs, X, ann, off = n[0] / float(b[244:252]), {}, [], 0
    for i, lab in enumerate(f["label"]):
        seg = [raw[r * sum(n) + off:r * sum(n) + off + n[i]] for r in range(nrec)]
        off += n[i]
        if "Annotation" in lab:
            for rec in seg:
                for tal in rec.tobytes().split(b"\x00"):
                    p = tal.split(b"\x14")
                    if len(p) > 1 and p[1] in (b"T0", b"T1", b"T2"):
                        ann.append((float(p[0].split(b"\x15")[0]), p[1].decode()))
        else:
            g = (float(f["pmax"][i]) - float(f["pmin"][i])) / (float(f["dmax"][i]) - float(f["dmin"][i]))
            X[lab.strip(".").upper()] = [g * v for s in seg for v in s]
    return X, ann, fs


NB = {"C3": ["FC3", "CP3", "C1", "C5"], "C4": ["FC4", "CP4", "C2", "C6"],
      "P3": ["CP3", "PO3", "P1", "P5"], "P4": ["CP4", "PO4", "P2", "P6"]}
BASIS = {}


def basis(m, fs):
    if (m, fs) not in BASIS:
        w = [.5 - .5 * math.cos(2 * math.pi * i / (m - 1)) for i in range(m)]
        ks = [k for k in range(m // 2) if 8 <= k * fs / m <= 13]
        BASIS[m, fs] = [[[w[i] * fn(2 * math.pi * k * i / m) for i in range(m)]
                         for fn in (math.cos, math.sin)] for k in ks]
    return BASIS[m, fs]


def coefs(x, B):
    mu = fmean(x)
    x = [v - mu for v in x]
    return [complex(math.sumprod(x, c), -math.sumprod(x, s)) for c, s in B]


def wilcoxon(d):                                                # exact two-sided signed rank, no ties
    o = sorted(d, key=abs)
    n = len(o)
    W = sum(i + 1 for i, v in enumerate(o) if v > 0)
    c = [1] + [0] * (n * (n + 1) // 2)
    for r in range(1, n + 1):
        for s in range(len(c) - 1, r - 1, -1):
            c[s] += c[s - r]
    W = min(W, n * (n + 1) // 2 - W)
    return min(1.0, 2 * sum(c[:W + 1]) / 2 ** n)

# --- unity: is one awake brain one coherent region, compared with two half-brains spliced together? ---
LEFT = {"FC3": ["F3", "C3", "FC1", "FC5"], "FC5": ["F5", "C5", "FC3", "FT7"],
        "C3": ["FC3", "CP3", "C1", "C5"], "C5": ["FC5", "CP5", "C3", "T7"],
        "CP3": ["C3", "P3", "CP1", "CP5"], "CP5": ["C5", "P5", "CP3", "TP7"],
        "P3": ["CP3", "PO3", "P1", "P5"], "P5": ["CP5", "PO7", "P3", "P7"]}
MIRROR = str.maketrans("1357", "2468")
RIGHT = {k.translate(MIRROR): [c.translate(MIRROR) for c in v] for k, v in LEFT.items()}   # no shared neighbours


NWIN = 29


NROT, SKEW = 99, 1 / 160                                          # planted skew: up to one sample
rng = random.Random(1)
SITES = list(LEFT.items()) + list(RIGHT.items())


def load(path):
    """channel -> alpha coefficients, window by window"""
    X, _, fs = read_edf(path)
    m = int(2 * fs)
    B = basis(m, fs)
    need = {c for k, v in SITES for c in [k] + v}
    return {c: [v for i in range(NWIN) for v in coefs(X[c][i * m:(i + 1) * m], B)] for c in sorted(need)}


def sites(ch):
    out = []
    for c, nb in SITES:
        z = [a - (p + q + r + t) / 4 for a, p, q, r, t in zip(ch[c], *(ch[k] for k in nb))]
        s = math.sqrt(sum(abs(v) ** 2 for v in z))
        out.append([v / s for v in z])
    return out


def plant(ch):
    """same zero-lag coherence, no true lag (data + its time mirror), then a random fixed delay per channel"""
    out = {}
    for c, z in ch.items():
        d, nb = rng.random() * SKEW, len(z) // NWIN
        turn = [complex(math.cos(w), -math.sin(w)) for w in (2 * math.pi * (8 + k / 2) * d for k in range(nb))]
        out[c] = [v * turn[i % nb] for i, v in enumerate(z + [v.conjugate() for v in z])]
    return out


def solve(G, b):
    n, M = len(b), [r + [v] for r, v in zip(G, b)]
    for i in range(n):                                            # G is positive definite once site 0 is pinned
        for j in range(i + 1, n):
            f = M[j][i] / M[i][i]
            M[j] = [q - f * p for p, q in zip(M[i], M[j])]
    x = [0.0] * n
    for i in reversed(range(n)):
        x[i] = (M[i][n] - math.sumprod(M[i][i + 1:n], x[i + 1:])) / M[i][i]
    return x


def residual(I, R):
    """left-right part of I after removing the best I_ij = (a_i - a_j) R_ij, one delay per site"""
    n = len(I)
    Q = [[0.0 if i == j else R[i][j] ** 2 for j in range(n)] for i in range(n)]
    G = [[sum(Q[i]) if i == j else -Q[i][j] for j in range(1, n)] for i in range(1, n)]
    a = [0.0] + solve(G, [math.sumprod(I[i], R[i]) for i in range(1, n)])
    X = [[I[i][j] - (a[i] - a[j]) * R[i][j] for j in range(8, 16)] for i in range(8)]
    return (fmean(abs(v) for r in X for v in r),
            fmean(abs(X[i][j] + X[j][i]) / 2 for i in range(8) for j in range(i, 8)))


def test(Z, nw):
    """observed, null median, share beaten; the null randomises left-right phase and is refitted every draw"""
    nb = len(Z[0]) // nw
    dot = lambda x, y: sum(a * b.conjugate() for a, b in zip(x, y))
    C = [[dot(x, y) if (i < 8) == (j < 8) else 0j for j, y in enumerate(Z)] for i, x in enumerate(Z)]
    W = [[[dot(x[w * nb:(w + 1) * nb], y[w * nb:(w + 1) * nb]) for w in range(nw)] for y in Z[8:]] for x in Z[:8]]
    W = [[([c.real for c in e], [c.imag for c in e]) for e in row] for row in W]
    out = []
    for d in range(NROT + 1):
        ph = [2 * math.pi * rng.random() if d else 0.0 for _ in range(nw)]
        c, s = [math.cos(v) for v in ph], [math.sin(v) for v in ph]
        for i in range(8):
            for j in range(8):
                re, im = W[i][j]
                v = complex(math.sumprod(re, c) - math.sumprod(im, s), math.sumprod(im, c) + math.sumprod(re, s))
                C[i][j + 8], C[j + 8][i] = v, v.conjugate()
        out.append(residual([[v.imag for v in r] for r in C], [[v.real for v in r] for r in C]))
    o, nul = out[0], out[1:]
    return [(o[k], median(v[k] for v in nul), fmean(v[k] < o[k] for v in nul)) for k in (0, 1)]


own, fake = [], []
for u, _ in DATA:
    ch = load("data/" + u.split("/")[-1])
    own.append(test(sites(ch), NWIN))
    fake.append(test(sites(plant(ch)), 2 * NWIN))
n = len(own)
sd = (((NROT + 1) ** 2 - 1) / 12) ** .5 / NROT / n ** .5
res = {"n": n}
for k, name in enumerate(("cross_imag", "one_side_leads")):
    for tag, T in (("", own), ("planted_", fake)):
        res[tag + name] = {"observed": round(median(t[k][0] for t in T), 4),
                           "phase_null": round(median(t[k][1] for t in T), 4),
                           "z": round((fmean(t[k][2] for t in T) - .5) / sd, 2)}
res["verdict"] = ("void" if res["planted_cross_imag"]["z"] > 2.58 else
                  "held" if res["cross_imag"]["z"] > 2.58 else "failed")
print(json.dumps(res))
