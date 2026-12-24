"""fdb5cc3d: within one person, does alpha phase lock fall as signal complexity (T proxy) rises?
Eyes-closed eegmmidb run 2; the 3 recordings at 128 Hz are left out."""
DATA = [
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S001/S001R02.edf", "31a95e0a880e6c3d89960d9d62c144f24cc4e9f5d7e93c7f864ef61cd49e847e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S002/S002R02.edf", "666a9299341ece77522df050b1ddd128179a540548d82642ba975a65b4f6d84e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S003/S003R02.edf", "41044fea497e05650c4b1f4009011b44a50a6cefd55d5afa9e1d1b7988afd6e5"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S004/S004R02.edf", "32134f3ce7056fd6487855552636b8f93ea2d67631ef1da6f6474eda6040162f"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S005/S005R02.edf", "bdb498c613cd048a889899282e8f5491c23a76731f3c2be11800362b7bbcb836"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S006/S006R02.edf", "f114ee8be3445ff48c78422d4cc7b6b68ab83d79f06cb47634b1710796aeda4f"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S007/S007R02.edf", "9afdeee151fbbcf9ab5ab3537f8f647f0303d97f506048cfdcc6a99d8da809a7"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S008/S008R02.edf", "dcd82e2a2477c52ca4a3dc784d9c04a55f935f2ed9ff10cfe0ec880d56c60edc"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S009/S009R02.edf", "ca5a6f0a0fc6fe11696d5505c3db2b965136d85c4c0590f7c03af1b527b97242"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S010/S010R02.edf", "d44f5f6c774771bc2b6cdd6d29c7f558e11ad11e6198cf4603f473edd4b2074a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S011/S011R02.edf", "3d64573c6da6183ec5b8d230e38609d4d7f365a2aecbcc8a310c94d13c986f7e"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S012/S012R02.edf", "b4f7e8b1b083835899b7b6cbb58c582fd8290311135b3e0148c5b6ffee4f6b1a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S013/S013R02.edf", "f60098973655243b1ce53e1e1bfda84cabb9862849461aef58d170369f2700f0"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S014/S014R02.edf", "6294928380c0ad63219a2713b9f5488d570be1c0f1da72662668c1b4f5bc906d"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S015/S015R02.edf", "a4aae371744dcfe5febf36d2605ede4d704524f9971f5501c4316a077d91562a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S016/S016R02.edf", "129dccd14aab4f3c5761f1e301a9f75c9c0e408333fa4736771834dd0eab5d4a"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S017/S017R02.edf", "b0a760d49747671b62f7ec39cc147cdf4a3f1a6a7e2f898cddc4f5a0c8b73c5b"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S018/S018R02.edf", "61c88fcc56859ba2299afb7b1f72a288062826ca7ececf6898224dc9b52c7a70"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S019/S019R02.edf", "0e82a0cc44fd65c15b9cfaac7143a9915c1712d6286feb81396911e7d4c06925"),
    ("https://physionet-open.s3.amazonaws.com/eegmmidb/1.0.0/S020/S020R02.edf", "0fce787b1715bb3799b110bbdf72198fbb5d46af9b25d1c0f55014f245afdfb7"),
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

import json, math, os, sys
from array import array

SITES = "Fp1 Fp2 F7 F3 Fz F4 F8 T7 C3 Cz C4 T8 P7 P3 Pz P4 P8 O1 O2".split()
FS, WIN = 160, 2                      # Hz, s
DIR = os.environ.get("EDF_DIR", "data")


def edf(path):
    b = open(path, "rb").read()
    ns = int(b[252:256])
    nrec = int(b[236:244])
    f = lambda off, w: [b[256 + off * ns + i * w:256 + off * ns + (i + 1) * w].decode("latin1").strip() for i in range(ns)]
    lab = [x.strip(".").lower() for x in f(0, 16)]
    spr = [int(x) for x in f(216, 8)]
    pos, out = int(b[184:192]), {s.lower(): array("h") for s in SITES}
    for _ in range(nrec):
        for l, n in zip(lab, spr):
            if l in out:
                out[l].frombytes(b[pos:pos + 2 * n])
            pos += 2 * n
    return [list(map(float, out[s.lower()])) for s in SITES]


def lz76(s):
    i, c, n = 0, 0, len(s)
    while i < n:
        k = 1
        while i + k <= n and s[i:i + k] in s[:i + k - 1]:
            k += 1
        c += 1
        i += k
    return c


def solve(A, y):
    n = len(y)
    M = [r[:] + [v] for r, v in zip(A, y)]
    for i in range(n):
        p = max(range(i, n), key=lambda r: abs(M[r][i]))
        M[i], M[p] = M[p], M[i]
        for r in range(n):
            if r != i:
                f = M[r][i] / M[i][i]
                M[r] = [a - f * b for a, b in zip(M[r], M[i])]
    return [M[i][n] / M[i][i] for i in range(n)]


def z(v):
    m = sum(v) / len(v)
    s = math.sqrt(sum((x - m) ** 2 for x in v) / (len(v) - 1))
    return [(x - m) / s for x in v]


def corr(a, b):
    return math.sumprod(z(a), z(b)) / (len(a) - 1)


def ols(y, cols):
    X = [[1.0] * len(y)] + cols
    return solve([[math.sumprod(a, b) for b in X] for a in X], [math.sumprod(a, y) for a in X])


K = 40                                # 0.5 s Hann kernel at 80 Hz, centred on 10 Hz
H = [0.5 - 0.5 * math.cos(2 * math.pi * (k + 0.5) / K) for k in range(K)]
SH = sum(H)
KC = [2 * h * math.cos(2 * math.pi * 10 * (k - K / 2) / 80) / SH for k, h in enumerate(H)]
KS = [2 * h * math.sin(2 * math.pi * 10 * (k - K / 2) / 80) / SH for k, h in enumerate(H)]
N60 = -2 * math.cos(2 * math.pi * 60 / FS)


def person(path):
    x = edf(path)
    n = len(x[0])
    car = [sum(c) / len(x) for c in zip(*x)]
    ph, resid, apow, hf = [], [], [], []
    for ch in x:
        d = [a - m for a, m in zip(ch, car)]
        d = [d[i] + N60 * d[i - 1] + d[i - 2] for i in range(2, n)]     # null at 60 Hz mains
        y = [(d[i] + d[i + 1]) / 2 for i in range(0, len(d) - 1, 2)]    # 80 Hz
        h = [(d[i] - d[i + 1]) / 2 for i in range(0, len(d) - 1, 2)]    # high-pass: muscle
        m = len(y) - K
        c = [math.sumprod(KC, y[i:i + K]) for i in range(m)]
        s = [math.sumprod(KS, y[i:i + K]) for i in range(m)]
        ph.append([(a / (math.hypot(a, b) or 1), b / (math.hypot(a, b) or 1)) for a, b in zip(c[::4], s[::4])])
        resid.append([y[i + K // 2] - c[i] for i in range(m)])
        apow.append([a * a + b * b for a, b in zip(c, s)])
        hf.append([v * v for v in h[K // 2:K // 2 + m]])
    W = 80 * WIN
    nw = len(apow[0]) // W
    lock, la, lb, lz, ap, mu, za, zb = [], [], [], [], [], [], [], []
    half = lambda i: i % 2
    for w in range(nw):
        P = [p[w * W // 4:(w + 1) * W // 4] for p in ph]
        C = [[a for a, _ in p] for p in P]
        S = [[b for _, b in p] for p in P]
        tot, ta, tb = [], [], []
        for i in range(len(P)):
            for j in range(i):
                v = abs(math.sumprod(S[i], C[j]) - math.sumprod(C[i], S[j])) / len(C[0])
                tot.append(v)
                if half(i) == half(j):
                    (ta if half(i) else tb).append(v)
        lock.append(sum(tot) / len(tot)); la.append(sum(ta) / len(ta)); lb.append(sum(tb) / len(tb))
        q = []
        for r in resid:
            g = r[w * W:(w + 1) * W]
            med = sorted(g)[W // 2]
            q.append(lz76("".join("1" if v > med else "0" for v in g)))
        lz.append(sum(q) / len(q)); za.append(sum(q[::2])); zb.append(sum(q[1::2]))
        ap.append(sum(math.log(sum(a[w * W:(w + 1) * W]) + 1e-9) for a in apow) / len(apow))
        mu.append(sum(math.log(sum(a[w * W:(w + 1) * W]) + 1e-9) for a in hf) / len(hf))
    zl = z(lz)
    b = ols(z(lock), [zl, [v * v for v in zl], z(ap), z(mu), z([float(i) for i in range(nw)])])
    return {"lin": b[1], "quad": b[2], "alpha": b[3], "muscle": b[4], "raw": corr(lock, lz),
            "rel": corr(la, lb), "lzrel": corr(za, zb), "nw": nw, "lock": sum(lock) / nw, "lz": sum(lz) / nw}


def ci(v):
    n = len(v)
    m = sum(v) / n
    se = math.sqrt(sum((x - m) ** 2 for x in v) / (n - 1) / n)
    return [round(m, 4), round(m - 1.983 * se, 4), round(m + 1.983 * se, 4)]


def main():
    rows = [person(os.path.join(DIR, u.split("/")[-1])) for u, _ in DATA]
    r = {k: ci([p[k] for p in rows]) for k in ("lin", "quad", "alpha", "muscle", "raw", "rel", "lzrel")}
    if r["rel"][1] <= 0:
        verdict = "void"
    else:
        verdict = "held" if r["lin"][2] < 0 and not r["quad"][2] < 0 else "failed"
    print(json.dumps({
        "n_people": len(rows), "windows_min": min(p["nw"] for p in rows),
        "lz_slope_ci": r["lin"], "lz2_slope_ci": r["quad"], "alpha_slope_ci": r["alpha"],
        "muscle_slope_ci": r["muscle"], "raw_corr_ci": r["raw"], "split_half_r_ci": r["rel"],
        "posthoc_lz_split_half_r_ci": r["lzrel"],  # added after the verdict was seen; not in the rule
        "people_slope_negative": sum(p["lin"] < 0 for p in rows),
        "between_people_corr": round(corr([p["lock"] for p in rows], [p["lz"] for p in rows]), 4),
        "mean_lock": round(sum(p["lock"] for p in rows) / len(rows), 4),
        "verdict": verdict}))


main()
