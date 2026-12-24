"""cdce9a8d: does the delay-free 8-13 Hz asymmetry follow eye state or time?
S001-S040. Run 1 eyes open, run 2 eyes closed, run 3 eyes open (hand task), in that order.
Every cosine compares two half-runs. d = cosine(1,3) - cosine(1,2), per person.
Rule: void if median within-run cosine < .3; held if 95% CI of median d is above 0; else failed."""
DATA = [
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S001/S001R01.edf", "4743b736131a7e147c150e8b37711029b6cda5e356c4b3e8261a03cdcaaf8b0c"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S001/S001R02.edf", "31a95e0a880e6c3d89960d9d62c144f24cc4e9f5d7e93c7f864ef61cd49e847e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S001/S001R03.edf", "3427c8d01bff1380bc9ab9f27a35ece2af5dfadf3e291bbc05eb66e4dadbfe2e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S002/S002R01.edf", "d542689b31c977838f20b1a2062865b98ecf10a7e9702f56f101000d47f2ec68"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S002/S002R02.edf", "666a9299341ece77522df050b1ddd128179a540548d82642ba975a65b4f6d84e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S002/S002R03.edf", "cbabe29620b19978454bc429f59976f6ee8f32f6392e4fcdf7e463981248072c"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S003/S003R01.edf", "2af68afa8d4f158a7ae7f3903b66f0947925880639b7a8b5b6bb13b0c6c50f96"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S003/S003R02.edf", "41044fea497e05650c4b1f4009011b44a50a6cefd55d5afa9e1d1b7988afd6e5"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S003/S003R03.edf", "ebf184ea51d9aa3178190583f428db02f184e22412ff300a5f224776d1e8dbb4"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S004/S004R01.edf", "23e9645f492488d2376ac3a606d177043efc6e5fb00281c2d6648e4b06a6ce62"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S004/S004R02.edf", "32134f3ce7056fd6487855552636b8f93ea2d67631ef1da6f6474eda6040162f"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S004/S004R03.edf", "b24e3ae9d302935be06c0905d1e925ad68a94b4a5b20dc659cbc63bb8481d503"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S005/S005R01.edf", "f84f58d7d96bce1700af8b2c9e333d66e4b2183e34b3ed5634840fff37845af0"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S005/S005R02.edf", "bdb498c613cd048a889899282e8f5491c23a76731f3c2be11800362b7bbcb836"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S005/S005R03.edf", "3bf2695b66661a274bb099dd093c8f2eb4ede8a7068ec4bfd0a1fe9f4bfc0e18"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S006/S006R01.edf", "bfe32b925fdd469c90ce6913f7409cf85e4492b40d36c77b83511592d6e4c647"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S006/S006R02.edf", "f114ee8be3445ff48c78422d4cc7b6b68ab83d79f06cb47634b1710796aeda4f"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S006/S006R03.edf", "1bedb6634f28af44942c14901aa82f420858bc367fd5830482b4e8cf7a28bbf1"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S007/S007R01.edf", "2ca422c6076860f12bce174799c5d7e85cae46b7b09a8e8519681d0f82168b22"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S007/S007R02.edf", "9afdeee151fbbcf9ab5ab3537f8f647f0303d97f506048cfdcc6a99d8da809a7"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S007/S007R03.edf", "af7f2fe4fc8ae5b727a2cee5e41a58ad0aca7907f0da83b67a754ea7e94ff3a9"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S008/S008R01.edf", "678e47541d9903c300ba7811554ad1f8bfbe2bff086407cb4ff489d2d0e507bc"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S008/S008R02.edf", "dcd82e2a2477c52ca4a3dc784d9c04a55f935f2ed9ff10cfe0ec880d56c60edc"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S008/S008R03.edf", "ab3ea90d829e1e2e10bb6e551e828e66ac6262ec7bc24e2e17db6e1e350088fe"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S009/S009R01.edf", "37f117b69060f2c784d74fe973d6af30b3b978f9c7c127324273f5741749bb2e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S009/S009R02.edf", "ca5a6f0a0fc6fe11696d5505c3db2b965136d85c4c0590f7c03af1b527b97242"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S009/S009R03.edf", "f5718a37aa5ea43c8f52dd01326ce09568a71f52e1b2750e0e8e2145e88b6e4a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S010/S010R01.edf", "0d694b503e5ea0f6088a790f09390efb1be2688ad92213f5e82fa2f343cd18c4"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S010/S010R02.edf", "d44f5f6c774771bc2b6cdd6d29c7f558e11ad11e6198cf4603f473edd4b2074a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S010/S010R03.edf", "49016ed40a1c17164b7b56031d567ee96b00b0b3755fab072c1d78db9ccdab73"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S011/S011R01.edf", "374dfa06c6df18e3bd324f4c8aefa462bacb6bf9dcbfe8d58ae6e84ed2bbc443"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S011/S011R02.edf", "3d64573c6da6183ec5b8d230e38609d4d7f365a2aecbcc8a310c94d13c986f7e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S011/S011R03.edf", "369bc902a59bf9a9d480c2bad2a4b165b83716c7cba5760c2ce0e6500f120443"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S012/S012R01.edf", "ad02ce8943d45f07bcf6f69714a61005e570f3fd26f0e8e1bac38c7ad80fcc73"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S012/S012R02.edf", "b4f7e8b1b083835899b7b6cbb58c582fd8290311135b3e0148c5b6ffee4f6b1a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S012/S012R03.edf", "d2af7bd93c37e741a77f8f0f611abe3b15baf1a3db65eced1bbd1011f3b193aa"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S013/S013R01.edf", "6f41486d61f25ea3c38608b650f4e9a19d5e6782113fa184408049267fd75310"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S013/S013R02.edf", "f60098973655243b1ce53e1e1bfda84cabb9862849461aef58d170369f2700f0"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S013/S013R03.edf", "b3ccfde504fe3bc9377495c2b70feabcc415a2facdbea1ab0d33e4644f7fde66"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S014/S014R01.edf", "9ff971d9225e764428182bf4833ce5a60e620b7b157df9798ea6266070442433"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S014/S014R02.edf", "6294928380c0ad63219a2713b9f5488d570be1c0f1da72662668c1b4f5bc906d"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S014/S014R03.edf", "670c197481bd1761f1393c3f33e7c286f5966f483493cb6d2e05ff23de93c6a9"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S015/S015R01.edf", "79564c46036cd6c3d1371811f2cc426c9ac14d09d7da3dcf935a65d1a633c9c6"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S015/S015R02.edf", "a4aae371744dcfe5febf36d2605ede4d704524f9971f5501c4316a077d91562a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S015/S015R03.edf", "9de915e373fc372b372cbe9c59692c7c961dc9d2ff12cbffcdc99190a1bac99d"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S016/S016R01.edf", "a0396eaa7765e822a9520e78321044f7296888442e6258f3e33c550228d84576"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S016/S016R02.edf", "129dccd14aab4f3c5761f1e301a9f75c9c0e408333fa4736771834dd0eab5d4a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S016/S016R03.edf", "976bcc77f002affd1833ecf5adbe73eca86d1d1b9e2ccaa0d8712095498cea4a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S017/S017R01.edf", "051e38a4601ef46f4e5be488f06e3a6c0cf53263d6166075dd94cbddec38624c"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S017/S017R02.edf", "b0a760d49747671b62f7ec39cc147cdf4a3f1a6a7e2f898cddc4f5a0c8b73c5b"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S017/S017R03.edf", "19911c4a9a693eaed4addcee0ffd78589dc3fe35724079081079ad29e56c911b"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S018/S018R01.edf", "664012489cbc59928d2bbd665e4f3d557421e9ecec7a8ff6f46faa64ea9e7028"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S018/S018R02.edf", "61c88fcc56859ba2299afb7b1f72a288062826ca7ececf6898224dc9b52c7a70"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S018/S018R03.edf", "6538d4a1fe7df53296897dc6efb2274e78429346086c6383db9c58af16c46251"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S019/S019R01.edf", "2c542b11398dfe863ffdfa3e94aa8ee3fe6414b5ca384c7a242b018dd9e9df12"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S019/S019R02.edf", "0e82a0cc44fd65c15b9cfaac7143a9915c1712d6286feb81396911e7d4c06925"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S019/S019R03.edf", "27c074fa068c8e6c8b38479d83f99ae810ca06f2d60ed76339f30c3da111f385"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S020/S020R01.edf", "da48b7d4ed805218e12c70c775b47a3a111670901e06e7de843916c579278693"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S020/S020R02.edf", "0fce787b1715bb3799b110bbdf72198fbb5d46af9b25d1c0f55014f245afdfb7"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S020/S020R03.edf", "4660edd9962577ceac6e35db1a5c0756fbdfa954a77f479dc8aa3e3b3819f453"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S021/S021R01.edf", "983781fb39c3a747051a04f23484164de485b97ba43a7fd63fd8fe3d7f6f6f3c"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S021/S021R02.edf", "cbb27fbbb61a98a9e7edd1f0aefdc5a94d964eea0ca16fe3b752aba6b38ec399"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S021/S021R03.edf", "3404a07e58a4054c33bb554133d7988bc19fa5f2dff5ed74e1669862c44869a4"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S022/S022R01.edf", "496fc1ca74a265ea0f888b9334ac8b16168ab201dfec3eb7d932e68a5348edc5"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S022/S022R02.edf", "1e302df13c28a0cf311c54b205a42155198f2c580e2d3d4e00f6ac66dd5436e1"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S022/S022R03.edf", "2c7f904749e97f1acf45a98079c515ff40f15234d0463917d5f99dfd4763797e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S023/S023R01.edf", "3dc49252e5969854b3c0b9126058e3a9f28efcddd61a6f570702ee3043fec0fb"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S023/S023R02.edf", "e75a898d302ec8aae307d84835922dae6c298607e9a09a95fbaa9d90452831ec"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S023/S023R03.edf", "a2f2a6ed190a2381db55e49223fda8526bd0a603bc339f862046604352cceefb"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S024/S024R01.edf", "abd9b141d8e2853e30a126a891929bf99f22661e27f571f02d5f6a415b40841a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S024/S024R02.edf", "23634177bf16de6e243a1c7f0902043ccef5befca66b0504950cd45e08cc6e6f"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S024/S024R03.edf", "add2fbc9ed9bac885c6c192f7dc4cbfee1872da48da7423e2b06955bb200e0da"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S025/S025R01.edf", "d630db7ef42ec83068197a587f93bd71e218e3d592e190e79111b414633d7fed"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S025/S025R02.edf", "a7a4ad734563e92b931f990bcfad62a6d03daaa273c7a4b9f039c3030c1536d7"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S025/S025R03.edf", "19a6350b61d317385b80ffd2b7d7f4a23fa889a9b8a3c978db630f004a88fa3f"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S026/S026R01.edf", "2c4c52f3afd7dc4742bc1b009744da1172bb9c4f45546acee2fef230931d411b"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S026/S026R02.edf", "462ce4f1335dcfc319fa4d706b6a23467512366055f0e3283a836a0232891cbb"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S026/S026R03.edf", "5ef33f46f67a415ce54210af6ccd112f00a517cba357489f4cb66da7d2e9265f"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S027/S027R01.edf", "16ae12914a9c301b652d64f1d6337e6e31edbc4f64f9c222c3670dd7157ecf21"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S027/S027R02.edf", "c0ef16b97e2fff2692e400825728ca3c102b359634ac34a08fd2307f14b05d96"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S027/S027R03.edf", "59493f105a7531b67e6cc52c1ace3c2fc248800077015c4dcb417b7c6ca6f3fb"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S028/S028R01.edf", "7aefa2fd7d92490654beb7deb417dd5e04c9d7c924716c16a48ee3d73ad6c3ce"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S028/S028R02.edf", "3663ccafe904bbf31e929a7999a03e8c387aa645b5a90c8d11b0a8bf751f3d7d"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S028/S028R03.edf", "2137c12dbba064b5181dc83d7d385047ba7f33874679be51bc17bef2a566bdd6"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S029/S029R01.edf", "48641d0db6e810c96273d8c26d52510132ae503badf74471558b7c12306265b2"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S029/S029R02.edf", "7eff9783f20f4d3521ae877f26d7b2c87c609a920e16d12e5479072c2cb65671"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S029/S029R03.edf", "8e65ac9c88f3dc61adafbdc6809c1bcb9a46bc9ec911239fc8fd7726416e2b5b"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S030/S030R01.edf", "3b0b3d390a9d15b30f95230729a24d5b8a2a55b22ae6ab9ee0c18653068d22e8"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S030/S030R02.edf", "0527816f344412f459589c2e29a24f87f956c5ed63328755ef06151c96d1ea0e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S030/S030R03.edf", "d4ea66ddb38572d264851ffe4e1468e206593c2789e675ef29d18ef7c2767e5e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S031/S031R01.edf", "55d1e8e8145b8eb6778468b55020662275d152d34f33e18c2893b70605175fa3"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S031/S031R02.edf", "e1f18d1810f486b34075e9b2ba9f028e303b5f548c2477d1340ed4ce0f578bf6"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S031/S031R03.edf", "f9d75722d2b3412a9b9da296dd28185d54f6b5471082f7952c2cfa51212f6845"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S032/S032R01.edf", "ba99cf38dc94b4408469708227736b388eab4cee0a0fb27ecba353ac4348757e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S032/S032R02.edf", "2cf498af92415c18090d52e96ca5977a63ba2041368dd87df761f037f41ce526"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S032/S032R03.edf", "5cf58f6d8f7b5771cfaa660754a73759e71d7cb5eb4d207bfaaafa815c3e4729"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S033/S033R01.edf", "5801c97826b681eddd76641707c479385742b0fa35e5fae0935a81fd139fc646"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S033/S033R02.edf", "9a4872573c4ba67267f49d8c2d286776792fdbfe76dbd10c696950cdb34f6e90"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S033/S033R03.edf", "7b062b51f8af082de4aea5b514db3ec97db2dad908166f4781566218458443c4"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S034/S034R01.edf", "62814a71a5926f51efe322e6f959b0c6a7b18da7603474a4daa3de3cd4ac2718"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S034/S034R02.edf", "5a59bca545dfc4fcafeb49a9c11bace3a0c91029c941c9f2a46fef9904681514"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S034/S034R03.edf", "5605f6ea99761ffa6ef64072b3f74688b3483656fe60ec711abec72e90a4bad8"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S035/S035R01.edf", "c3f65f266df7240a795efc209424b75cd86a30823f63795b51a62deb095f4700"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S035/S035R02.edf", "877f3cbaee32e10af7a724be0d709a3a9dc4121a4068b7e4ae418300830990c9"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S035/S035R03.edf", "030e8222c98a22dac34b41a08b60208dd1b314ff3b805d0a7e102b455cd279fa"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S036/S036R01.edf", "dbdda796236e1262d7dd1758d7b4c80762b1865047b8bd2b28d59d273fc4f789"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S036/S036R02.edf", "0dcc07f8b1362772a26db20e0e8ce9426c463973741bf6ef0079f897771ded0c"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S036/S036R03.edf", "e9ec8c8a0fba4c7bf9de6db237bb6bd1ac4a3d5d6d273f9e37a0253ff4d431a7"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S037/S037R01.edf", "51182f52a9316783ef7d393bc1354efcac916524dfa826b3519b132bf516f7db"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S037/S037R02.edf", "9d4da39ddfef739b7a2b0b4fc6e9a748cce3c227c665f6a05fcc8a7da91feb9f"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S037/S037R03.edf", "b08e4b04625ff65ddacad42cdfc403952e391e976ca1451c6c485f6477f290ab"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S038/S038R01.edf", "cf352ddee891d1f3f6c6aa3fb4e947ae0c89b9dcb2edd0cb2c75defa5c5eb2e1"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S038/S038R02.edf", "7af50c7caa2b873015cabd726bc47ac5dc57de2ae61d151e278dd2613aca3681"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S038/S038R03.edf", "6d703baf9b57dec7da30d953deb26c24f93ce290240ca136d707ed5a273cd442"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S039/S039R01.edf", "b1c5ca3e506c3dc0d7dc855f3908b5d4ac3b1839e9fac8e7dd316eaaa50f953e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S039/S039R02.edf", "e54936d509c572066383ae4250e28f41e9990bad464c26eaa10e248667464483"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S039/S039R03.edf", "966a6c64ac3e79dcd455917fdb1b298b812bd8164b77089f560ab6fe0a93d941"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S040/S040R01.edf", "45423b0cfc992bee8cede102265968d424d3731a6a7f2c8fb4a714f4ba3dfe61"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S040/S040R02.edf", "3f9cb083e7c2677528a1f4d23243a062c3ea3498fde899803ae752fd29f9c2db"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S040/S040R03.edf", "0ad4d13fe0bdf89731358eb2ef45bfd1e3d6ccb5704ec601a5b548a18395beb5"),
]
import array, json, math, os, random
from statistics import median

LAG = 4  # samples = 25 ms
CH = "fp1 fp2 f7 f3 fz f4 f8 t7 c3 cz c4 t8 p7 p3 pz p4 p8 o1 o2".split()
dot = math.sumprod

def load(path):
    raw = open(path, "rb").read()
    ns, hb, nr, dur = int(raw[252:256]), int(raw[184:192]), int(raw[236:244]), float(raw[244:252])
    lab = [raw[256 + 16 * i:272 + 16 * i].decode().strip(" .").lower() for i in range(ns)]
    n = [int(raw[256 + ns * 216 + 8 * i:264 + ns * 216 + 8 * i]) for i in range(ns)]
    v = array.array("h", raw[hb:hb + nr * sum(n) * 2])
    tot, out = sum(n), []
    for c in CH:
        i = lab.index(c)
        o = sum(n[:i])
        out.append([float(q) for r in range(nr) for q in v[r * tot + o:r * tot + o + n[i]]])
    return out, n[0] / dur

def band(x, fs):
    """Symmetric FIR, 8-13 Hz, 1 s long; output scaled to unit variance."""
    h = int(fs / 2)
    k = [((math.sin(2 * math.pi * 13 * t / fs) - math.sin(2 * math.pi * 8 * t / fs)) / (math.pi * t)
          if t else 10 / fs) * (0.5 + 0.5 * math.cos(math.pi * t / (h + 1))) for t in range(-h, h + 1)]
    out = []
    for c in x:
        m = sum(c) / len(c)
        c = [q - m for q in c]
        y = [dot(k, c[i:i + len(k)]) for i in range(len(c) - len(k) + 1)]
        s = math.sqrt(dot(y, y) / len(y))
        out.append([q / s for q in y])
    return out

def stat(y, fs):
    """Antisymmetric lagged covariance, channel delays removed, for odd and even 2 s blocks."""
    b, keep, n = int(2 * fs), int(1.5 * fs), len(y)
    A = [[0.0] * (n * n) for _ in "oe"]
    S = [[0.0] * (n * n) for _ in "oe"]
    nb = len(y[0]) // b // 2 * 2
    for q in range(nb):
        z = [c[q * b:q * b + keep] for c in y]
        e, l = [c[:-LAG] for c in z], [c[LAG:] for c in z]
        for i in range(n):
            S[q % 2][i * n + i] += dot(z[i], z[i]) / keep
            for j in range(i):
                a = (dot(e[i], l[j]) - dot(e[j], l[i])) / 2 / (keep - LAG)
                s = dot(z[i], z[j]) / keep
                A[q % 2][i * n + j] += a; A[q % 2][j * n + i] -= a
                S[q % 2][i * n + j] += s; S[q % 2][j * n + i] += s
    R = [undelay(a, s, n) for a, s in zip(A, S)]
    return R

def undelay(A, S, n):
    """Residual of A after the least-squares fit A_ij = S_ij (d_i - d_j)."""
    G = [[0.0 if i == j else S[i * n + j] ** 2 for j in range(n)] for i in range(n)]
    rhs = [dot(S[i * n:i * n + n], A[i * n:i * n + n]) for i in range(n)]
    d = [0.0] * n
    for _ in range(1000):
        for i in range(n):
            d[i] = (rhs[i] + dot(G[i], d)) / sum(G[i])
    return [A[i * n + j] - S[i * n + j] * (d[i] - d[j]) for i in range(n) for j in range(n)]

def cos(a, b):
    return dot(a, b) / math.sqrt(dot(a, a) * dot(b, b))
runs = {}
for u, _ in DATA:
    f = os.path.basename(u)
    x, fs = load("data/" + f)
    runs.setdefault(f[:4], {})[f[5:7]] = stat(band(x, fs), fs)
P = list(runs.values())
def across(p, q, a, b):
    return sum(cos(u, v) for u in p[a] for v in q[b]) / 4
n = len(P)
w = [median(cos(*p[r]) for p in P) for r in ("01", "02", "03")]
b12, b13 = [across(p, p, "01", "02") for p in P], [across(p, p, "01", "03") for p in P]
o13 = [across(P[i], P[(i + 1) % n], "01", "03") for i in range(n)]
d = [a - b for a, b in zip(b13, b12)]
rng = random.Random(0)
boot = sorted(median(rng.choices(d, k=n)) for _ in range(4000))
ci = [boot[100], boot[3899]]
verdict = "void" if median(w) < 0.3 else ("held" if ci[0] > 0 else "failed")
print(json.dumps({"people": n, "within_1_2_3": [round(v, 3) for v in w],
                  "between_1_2": round(median(b12), 3), "between_1_3": round(median(b13), 3),
                  "other_person_1_3": round(median(o13), 3),
                  "diff": round(median(d), 3), "diff_ci": [round(v, 3) for v in ci],
                  "diff_positive": sum(v > 0 for v in d), "verdict": verdict}))
