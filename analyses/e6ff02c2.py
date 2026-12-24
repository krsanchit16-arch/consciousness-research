"""e6ff02c2: eyes open (run 1). Unity excess from lagged coherence, blind to field spread."""
DATA = [
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S021/S021R01.edf", "983781fb39c3a747051a04f23484164de485b97ba43a7fd63fd8fe3d7f6f6f3c"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S022/S022R01.edf", "496fc1ca74a265ea0f888b9334ac8b16168ab201dfec3eb7d932e68a5348edc5"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S023/S023R01.edf", "3dc49252e5969854b3c0b9126058e3a9f28efcddd61a6f570702ee3043fec0fb"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S024/S024R01.edf", "abd9b141d8e2853e30a126a891929bf99f22661e27f571f02d5f6a415b40841a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S025/S025R01.edf", "d630db7ef42ec83068197a587f93bd71e218e3d592e190e79111b414633d7fed"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S026/S026R01.edf", "2c4c52f3afd7dc4742bc1b009744da1172bb9c4f45546acee2fef230931d411b"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S027/S027R01.edf", "16ae12914a9c301b652d64f1d6337e6e31edbc4f64f9c222c3670dd7157ecf21"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S028/S028R01.edf", "7aefa2fd7d92490654beb7deb417dd5e04c9d7c924716c16a48ee3d73ad6c3ce"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S029/S029R01.edf", "48641d0db6e810c96273d8c26d52510132ae503badf74471558b7c12306265b2"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S030/S030R01.edf", "3b0b3d390a9d15b30f95230729a24d5b8a2a55b22ae6ab9ee0c18653068d22e8"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S031/S031R01.edf", "55d1e8e8145b8eb6778468b55020662275d152d34f33e18c2893b70605175fa3"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S032/S032R01.edf", "ba99cf38dc94b4408469708227736b388eab4cee0a0fb27ecba353ac4348757e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S033/S033R01.edf", "5801c97826b681eddd76641707c479385742b0fa35e5fae0935a81fd139fc646"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S034/S034R01.edf", "62814a71a5926f51efe322e6f959b0c6a7b18da7603474a4daa3de3cd4ac2718"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S035/S035R01.edf", "c3f65f266df7240a795efc209424b75cd86a30823f63795b51a62deb095f4700"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S036/S036R01.edf", "dbdda796236e1262d7dd1758d7b4c80762b1865047b8bd2b28d59d273fc4f789"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S037/S037R01.edf", "51182f52a9316783ef7d393bc1354efcac916524dfa826b3519b132bf516f7db"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S038/S038R01.edf", "cf352ddee891d1f3f6c6aa3fb4e947ae0c89b9dcb2edd0cb2c75defa5c5eb2e1"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S039/S039R01.edf", "b1c5ca3e506c3dc0d7dc855f3908b5d4ac3b1839e9fac8e7dd316eaaa50f953e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S040/S040R01.edf", "45423b0cfc992bee8cede102265968d424d3731a6a7f2c8fb4a714f4ba3dfe61"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S041/S041R01.edf", "5fec76892825c885cb231c16424e497fa7b0bc5d255f15117c2f896da85a27bb"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S042/S042R01.edf", "34f1adbcb0155953eb68874d9a23cc1a8d7ce57a507bc6ceea9189b410d38439"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S043/S043R01.edf", "49151f1f618da69d7de8bea138e21c0d1f7f9833bdc8b23a9a98c95dbf0120db"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S044/S044R01.edf", "ca0199eeca73ce7b30843e2a06baacca5cfcdc4750cd01a1e237af6feec5dccf"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S045/S045R01.edf", "99ed18a81e6d86970dcef27b3bf1ad6d4adf01477b4560aa5e198673de2992bf"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S046/S046R01.edf", "49b18f6779e3fdb549c80551379d76ab5fa7f9faa429e171bf4cd38f121ae5d7"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S047/S047R01.edf", "e9e5061be6fea706fdbf03bbc9d0d8de48476d036553a06ff0117c98b60303c2"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S048/S048R01.edf", "c614f7a42eee90e494006d410917f21c7cc14e04f6cf86e0728437c636286171"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S049/S049R01.edf", "bdfcb91b7c914a621617d59cd6f132c9f3229f64f22084e57904232e84c2eaf9"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S050/S050R01.edf", "8407057efedd6e133b5e7b13caba82c90654d2697288d35b27b7fc33aeb4f522"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S051/S051R01.edf", "47fed7512d9d7d87c2f85deae9f5c8e80c9734b44352ade28655e8a27ba0ecca"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S052/S052R01.edf", "8346bfe5bae53f3a82438211538a6482d4e1c885b5b70953b862a4d30fc0bc26"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S053/S053R01.edf", "72184f7aad1257f85cc97ea9afbe7c6e80b4cc3c202403a1323a648955d2d327"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S054/S054R01.edf", "329625cd03103c4162f6de3c409f3664c68481979263f56e50b8dae272e27f7f"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S055/S055R01.edf", "38df022c18db1a69e74261fefd85f397b0b55b457384c4c7208ef00f7f6231c6"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S056/S056R01.edf", "29f8a7a25c02b872dbbf0cb52475ed55b45fd3b5a90e2fc5025691ff389b04b3"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S057/S057R01.edf", "0b5b499f95a86f7c04d63cef9489f04a81a335eac0c80ec8897eace504c0205a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S058/S058R01.edf", "6a3d55038d5198b06772b43243f2009436a23c41696e98b57d8d98acd2008df1"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S059/S059R01.edf", "b8b6001fbd9853ab9cf3cc7dc2c40fe0547fd8904044d4bb5b654a083d6f1584"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S060/S060R01.edf", "ae25d2c837966144341798b0bd0cbcba1b0eddd28a6b31502f813a41fd6ad1d5"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S061/S061R01.edf", "b0728cf10eb1885b0d5cbb9fadc43dc1625dcd892b043f05f7a55a375ad1a3eb"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S062/S062R01.edf", "3a2d4ed688479495bf9312be25dcd3ffbf393ba786f185700b611e9b95dbd4ef"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S063/S063R01.edf", "19e89fec35b5227c3ddd5a031668a7311264610cde156def93771adc15685af6"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S064/S064R01.edf", "e208a4c403cb3597ee704d7b59918e86faf195fdaa28587b84efc86708109219"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S065/S065R01.edf", "2f6d0594f0207077831c620c299d84ad49cfa36c12af43a32bdbc129f0d9d703"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S066/S066R01.edf", "6511edb550c0b24d34f0fdd8ce50bd61202130524099c1e087aa92e258bdacb9"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S067/S067R01.edf", "7a869d87fe690e94b63ae466a2f8a888d8baf3a028c1be35b6d7fc2b80cb5eb9"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S068/S068R01.edf", "7f528d62c8d4b342ff2f958ec6571d425f7d3926f0832ece121fa162efccab1c"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S069/S069R01.edf", "8da5f1695c8c03bcc530dc1478ff74749380d579a5ca84d6232e1df1815071f4"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S070/S070R01.edf", "5dbb88fd5e39ce0aae257321765c2b9fd67ee9248993c55fdcccf79605442f23"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S071/S071R01.edf", "55ee9a28e1496f5b730ccbeaf859063b2dcc9f11039905e6fbe04fd7fbeb38d2"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S072/S072R01.edf", "7742f6c605fd73b04ca4ddb7dbc1db4a11cae8497107d3720cae64bcf1fa32a3"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S073/S073R01.edf", "be8473cb11d653152f32965bfc62691bae4b3df7fbc1e193840667f5912cfb73"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S074/S074R01.edf", "5a9fed173c09eb34df7bfb6e79d6c15b616f2cf95c65bbed6b7b392acfa2ac3a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S075/S075R01.edf", "79c65d9990c6606d45d9c3be18ae7226cc97e4757955fd8675f313ff8f91b238"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S076/S076R01.edf", "86659701591d9e676b453556fd006a7501530d9f328050f2860060150b9ee75b"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S077/S077R01.edf", "1eed03d32fc8cc2cb57cf28fec4b380d56ce3bef548ad82b045d43d7f0ac82b1"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S078/S078R01.edf", "42899f0af33e3bc857c963066f250f261d4e76d73c0c7700d223b09d13ad495c"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S079/S079R01.edf", "5dbffbbbeb71b073533cd280510875199ac7b00e5c6225f95c1b88dcf2fbed1a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S080/S080R01.edf", "e02ada53d55ff4abf99928b1a5da1773023170f345d2c223a3a73b0362683d62"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S081/S081R01.edf", "e5aa41fe4d8447c05d0e3efb752f1312210db47de6a670da2c7c57b3cdb1bad8"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S082/S082R01.edf", "c36d3ce061cef168595ebbf3995891c60fcefa82dc1534f6dbc4fc6312d09ebe"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S083/S083R01.edf", "5f6e11cd2acd6244310fefb52a9754242e5fd67e9d1e9fbc148c40ba6c660815"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S084/S084R01.edf", "b8fe107728ed7e3057cc35faf2e66f91602dab9260b0ab2b0a64bfe6a3952434"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S085/S085R01.edf", "378774575493af619ad20aa110604dc98be465894a7f82ce8ef815e3e58b51ec"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S086/S086R01.edf", "32f1b040a3f8bbc6f3393a48b81ed911095fb0cd78859a129e918f675b3c4167"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S087/S087R01.edf", "5876a24fa07f5580ee8df69f00a069aeeeea2a22e08f3c6ba3678a3978f4a73a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S089/S089R01.edf", "fa4c6f60949968c607bf5105f9c80ea1a786b5bf6b15737077a9f256af66bfa3"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S090/S090R01.edf", "ef8e84de758cebfad15ee86d49bd134578ac5ff24154ece98e9e853c91356e34"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S091/S091R01.edf", "98db88036017237d6b096d1307927fcbb21aedd5412a55ec641912a9a8dc1cf4"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S093/S093R01.edf", "2d1bca83825b37f2186af5dbdb0c4d7c48d0a971903761a84c385d7dfeb3f54c"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S094/S094R01.edf", "b11fbdf3f5ecd11daaad702b58bdabaf1f15c82f045b7ed53dfd88855271a5bc"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S095/S095R01.edf", "dfc6a2fa8305ddc93e46704abac01c6c9138bb8cd69fd86ea6b29868940d0466"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S096/S096R01.edf", "005e6ffa9938042c262035797bcbab224dd6039236872416dbe0ec42cac91e49"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S097/S097R01.edf", "7bf7346caa9bd3effc06b27a1f0c4bd94e21a861047fefbf19e7b60ae76ca02f"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S098/S098R01.edf", "e908b862df484c6ffa822ccbb5658894cd3459fadd6c9d02b26e30bb9c392552"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S099/S099R01.edf", "9bdac81d159f0f6c153e4a48a72bcb1bc53ec0ae77a35df1263524016df3a937"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S101/S101R01.edf", "111b902998ad14ea66860661023c2e3132c8da06961afe0de02f71ddc4ee383c"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S102/S102R01.edf", "8eb9f4a85bd7854b545d00504f59d00ae4ba301011bcf3b562fb8d09ecb37d1d"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S103/S103R01.edf", "48dbfa8c73308311e3f7c7137b25cbf4a060775c1a460fb8496c50723b8fb231"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S104/S104R01.edf", "359e9f6ee1667782fc85dc9c9c963fd8327fcc78c7c24381c7be139b66f89dab"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S105/S105R01.edf", "712c423a028c67f2fa328bb427cf140fbbeca2fee90bec6c17fb54ed01ffec85"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S106/S106R01.edf", "605ac5d4ea9ca2170fa10ff85119297a77a7ccb7054b107294a903b911788c37"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S107/S107R01.edf", "08f3946647a37c1a9dff23a2821c23d5fc1421eaed08bd5b1e14291bf9166363"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S108/S108R01.edf", "2115183a713af1edb4ddbda03f35712340a2e1bfdc62f825e2b73f495d421291"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S109/S109R01.edf", "4547299bf4645e4afb08006d03b419e1273d4a3e853b8aa73d569e5a96dce8d0"),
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


def load(path):
    """8 left + 8 right Laplacian sites -> unit-power alpha coefficients over (2 s window, bin)."""
    X, _, fs = read_edf(path)
    m = int(2 * fs)
    B = basis(m, fs)
    out = []
    for side in (LEFT, RIGHT):
        for c, nb in side.items():
            lap = [a - (p + q + r + s) / 4 for a, p, q, r, s in zip(X[c], *(X[n] for n in nb))]
            z = [v for i in range(NWIN) for v in coefs(lap[i * m:(i + 1) * m], B)]
            s = math.sqrt(sum(abs(v) ** 2 for v in z))
            out.append([v / s for v in z])
    return out


def cohmat(Z):
    return [[sum(a * b.conjugate() for a, b in zip(x, y)) for y in Z] for x in Z]


def top_share(M):                                               # largest eigenvalue / n, power iteration
    n = len(M)
    v = [complex(1 + .01 * i, .02 * i) for i in range(n)]
    for _ in range(2000):
        w = [sum(a * b for a, b in zip(r, v)) for r in M]
        s = math.sqrt(sum(abs(a) ** 2 for a in w))
        v = [a / s for a in w]
    return s / n


def cross(M, f):                                                # mean over the 64 left-right pairs
    return fmean(abs(f(M[i][j])) for i in range(8) for j in range(8, 16))


NWIN = 29


def lagged(M):
    return top_share([[1j * z.imag for z in row] for row in M])


P = [load("data/" + u.split("/")[-1]) for u, _ in DATA]
n = len(P)
one = [cohmat(p) for p in P]
two = [cohmat(P[i][:8] + P[(i + 1) % n][8:]) for i in range(n)]
A, B = [lagged(M) for M in one], [lagged(M) for M in two]
C, D = [cross(M, lambda z: z.imag) for M in one], [cross(M, lambda z: z.imag) for M in two]
R = lambda v: round(v, 4)
p = lambda x, y: float("%.2g" % wilcoxon([a - b for a, b in zip(x, y)]))
held = median(A) > median(B) and p(A, B) < .01
print(json.dumps({"n": n, "verdict": "held" if held else "failed", "lagged_U_own": R(median(A)), "lagged_U_spliced": R(median(B)),
    "own_higher": sum(a > b for a, b in zip(A, B)), "p": p(A, B),
    "cross_imag_own": R(median(C)), "cross_imag_spliced": R(median(D)),
    "cross_own_higher": sum(a > b for a, b in zip(C, D)), "cross_p": p(C, D)}))
