"""f4b2c6aa: held-out test of constant REM exit rate and falling NREM exit rate (Sleep-EDF).
Predicted: REM ratio CI includes 1 and lies in 0.6-1.6; NREM ratio CI below 0.8."""
DATA = [
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4002EC-Hypnogram.edf", "76e8457a67eaaaa62c7f6cc6e098fbe1c0a9c3fa02fa90ea01460aa481d71e82"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4012EC-Hypnogram.edf", "b6323df8b3867a5fdbd80f0cd8233b59659ac496fa48c8c7277f48bfbb1d9a0e"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4022EJ-Hypnogram.edf", "5289ca8a9417307cbbf8b2a4e511909ac742c69d45c17aee7f1731a2a98c49ce"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4032EP-Hypnogram.edf", "0ef073c5cfba31459732be96cc51e7106d5650c1db1b9669f10c0482844c5641"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4042EC-Hypnogram.edf", "28ece9383d5c49f375a34d63c1226cd0eb8c5a4bb9f887eb80c18caccd3bc544"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4052EC-Hypnogram.edf", "4b3f236c98808407386c5c815ee0e2f68330e902dba3b744625981858cb668d9"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4062EC-Hypnogram.edf", "2f22cf8744e481f3fcb08b22ed884a7b382f5a7d88fea5a13afb6f526ad55e40"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4072EH-Hypnogram.edf", "a87fa7816b6b5c82b2d4d1f9d4b7ff3984232ab2af2a54eeb4b705cfba446f5a"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4082EP-Hypnogram.edf", "6e51f4ff704d9d0d82fdfd0faf32fa746c596a7f9647708ca5e7a3c0736ac841"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4092EC-Hypnogram.edf", "d8798c39a56fafbfbb54b371308e4f87913582666fabb3e4b8d765bf0fc4eb21"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4102EC-Hypnogram.edf", "b87e8a1e4068d0f6784bfd36c5c6fefbf852418941ed6491e50d1ba4e2376f8e"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4112EC-Hypnogram.edf", "fbba528361798834f24b7476672ef4958cb695ff9d17c6ea48117c266491a3d3"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4122EV-Hypnogram.edf", "47a19bf81c9bb6d16afc8f3f7296324420d07bd144372abb97e7aac5637a093c"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4142EU-Hypnogram.edf", "a0e130492b73876fd7cb6a1607a9f83dea31428e14fbba6ebcf28a771aecf3bb"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4152EC-Hypnogram.edf", "299112b745b5caf02a95ea00c7cc0b007c0f6fe5ce317d2d52d77011bc16f095"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4162EC-Hypnogram.edf", "a2c9b668ff1a85d607e49ea092f8def51f9c139d4add01b0033dccdcf09c01ba"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4172EC-Hypnogram.edf", "77dd452951e38478a061d5c7f03528670e8eb943091856db3b86ac690229af5f"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4182EC-Hypnogram.edf", "07b098b1d478ff8352d0061cdd122e1b5ab0cecf55444a334e4b1c208c79d602"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4192EV-Hypnogram.edf", "59bd5ea5c5a74356a284fab834e4e8130e7b95b37566419cc8de057594dc0474"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4202EC-Hypnogram.edf", "442624c325fed3858e64a0c444c66862df6395d4d424bfb465858103f35aa33d"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4212EC-Hypnogram.edf", "061c879670f183c06298670b1b64e592d729d5aacf1e94e3c05a620395fad3ab"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4222EC-Hypnogram.edf", "6764feef6441e068db6d6f1b1fc3f818cbed5dcecf24ffc5d1c827568444df5b"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4232EV-Hypnogram.edf", "5b6a46b7f1cc1774524677c71c4335b0ec917767c71c04afd7a026d5a1f4a9e6"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4242EA-Hypnogram.edf", "b29eafaab1b8f81cf2f11585463d69900317dab3101139acfd05ae8a51f00291"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4252EU-Hypnogram.edf", "0b607aa555bd3a372fd0ca275c9702905309a84f3f87bf3a363881cc5942bee5"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4262FC-Hypnogram.edf", "073ed5611a98bf2b12c3517c3bc07009ef848011246e8f2974b8811d317c9f95"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4272FM-Hypnogram.edf", "ee84605d437db8e2dbb42ad785154b6562ae49eb699f67356ec077f6d2674d20"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4282GC-Hypnogram.edf", "b6a7a68f20d179249b30eb41f93d485620f701f70cdeb3234c2d63b72800ced7"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4292GC-Hypnogram.edf", "23a070cbede288cf71ee041d4779080f699803843a6d4b8097a872942b601e3f"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4302EV-Hypnogram.edf", "bfecfffea38867faf10a881c0da04e4d50da19388d3f01328e44ec2109970f13"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4312EM-Hypnogram.edf", "49d415058e3ab0908c44ad36be4431737302684da693b4d8207d73e1710da00b"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4322EC-Hypnogram.edf", "e2d888237b9fc2092d82356d2ad592c5bbfce8d72eca2ef883aac6027d02daba"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4332FC-Hypnogram.edf", "b20269e2996d524e26ca3a433af837c8e44a8c948d44c1b38010682aae59813c"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4342FA-Hypnogram.edf", "aea17788608eea25abe7a282aa4914b62073515991e76eebd360f8d6dc715329"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4352FV-Hypnogram.edf", "0a36a8a5adce558d8dddf305a7755cd6a46d9e35b1164a6ec1d6f255be20342d"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4362FC-Hypnogram.edf", "13e4568c76fb57bfab7c4f1ff12081609dbe04947bd850dc728f8e5d6663c2bf"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4372FC-Hypnogram.edf", "3ca01f943a58b327530493911beaa0ea25594f4876bda1cc38951a9de092f235"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4382FW-Hypnogram.edf", "16d69d8a7bc5017b4c7af0aaad689aa634b2c638b4bb2fe7f8d64c8109a51457"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4402EW-Hypnogram.edf", "1053234b9c9c58569373207161074b6d1ffcc4693e1d0f722ae7e14336c1bc52"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4412EM-Hypnogram.edf", "5c03e5c699832c91b688eff8004829e7767e8f95cf748bd286d8fcd0e6a2c7e4"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4422EA-Hypnogram.edf", "36fe5d418f7e1726f9c10ca9a807ba72678b938fcb632984a10a704033da145e"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4432EM-Hypnogram.edf", "19bc1115502dc7a2e31fc6f817dc6fe1560de21d8e2c6a806a04e5b1a2ce5b21"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4442EV-Hypnogram.edf", "1d2c83c0b217a57f4f9b59f1b7efb4c6c79aa0b49bf9c5526a945a93baf1a92c"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4452FW-Hypnogram.edf", "8293fd807b176434ebcbb85a0a0e9406276b46265bbed3f1cb33f9b04f668802"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4462FJ-Hypnogram.edf", "5c94ccdade9c9365fb7003225cb99a393c505e0eb25cb72ff7648f8b27ca8ecc"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4472FA-Hypnogram.edf", "4efce6d76aac2869ff4c573d0ca0c550b3dee569e6562754e18e1b5e178ba09e"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4482FJ-Hypnogram.edf", "0f4fc4268884ed16b6fc4a151f60b624a1279b4de8b807221092963e07782fd2"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4492GJ-Hypnogram.edf", "3be7b6f38459261af41a3046fe48200a4db8c9c513227cc0ee8495737b0de28b"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4502EM-Hypnogram.edf", "09da37aa4f2c7bb090c631c49d1452fa0b776736e2319049cf5dc9ec09e9d79b"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4512EW-Hypnogram.edf", "414a4be8a5a5b41b7c479525ee6cf6b0afcb0a67d2de50be8077a586964821ec"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4522EM-Hypnogram.edf", "2d3f960276b8d0a021f29da5be1c3ae8e96f44cbc6157cc83c675347a7396e5c"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4532EV-Hypnogram.edf", "af71ed868eaa43a9acd5638d55689e44cfa0601343ce49b4d5c7603268617492"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4542FW-Hypnogram.edf", "9fa7ef036dc0c87576b0a353dde155bac5379e6328ad8b9f79ad77adc9c70cfd"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4552FW-Hypnogram.edf", "1dbebb9c05574ad02aa47ecc6dbcb9ae79c8c47d3db1939430e1825dff273210"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4562FJ-Hypnogram.edf", "abaea931376136b5cb05e12f04413e26821d79e1bf0e4d25753e8927f51f1fdc"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4572FC-Hypnogram.edf", "042bef1cf7c77e17c9187fba963457e029f7edd8057d52bccd863a64be0d5a48"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4582GP-Hypnogram.edf", "f4a38a3a84f7f41be1fb4f6c3123da213d88d1e3a40c8f857b8f68483bf93e9c"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4592GY-Hypnogram.edf", "4e15d37fd529a714afce9ee0781a0152bd3480476bce0e121107ae75a2eddc75"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4602EJ-Hypnogram.edf", "794d1fb5b2a1bdf5b24ef34bb0adeac08b7b1ef1c38e63587ec72431370a36f9"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4612EA-Hypnogram.edf", "e89cd5b46a7948bd02c2fe9656e4862d1d674caba820f503f78d0d17c7a12a32"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4622EJ-Hypnogram.edf", "b9712e1cbfae99276701db99ebfffa25684642425a892883f6684918cfb26e5e"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4632EA-Hypnogram.edf", "592358bfd3b07564b830a5ae2fbfda92c844c7407dc0370afcd23e6e276562c9"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4642EP-Hypnogram.edf", "7e92a705b135c343c7dd1e5797062a9df9ae71284d2c71cb326d6a6a42c2ffb7"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4652EG-Hypnogram.edf", "4818141d39aca0bcd2122de1ed78983cae489d7e145068dfe989291f566244c9"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4662EJ-Hypnogram.edf", "bb12848cfde5324b26cbc686cb0eb9a85f97f9b208ea81ef1d1c9452d9766bb1"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4672GV-Hypnogram.edf", "bb95c97dc66c2c9af5c330dbaa671ccdb9518f364df002b9f2a57318c58ca490"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4702EA-Hypnogram.edf", "491994eac91a17d4d81595a50ac57ea10f59333fe2873606ed91a8a094e3b548"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4712EA-Hypnogram.edf", "b08ed680ff10d7e6c8e2cb9c66c5df86b6a40211935e5376e181c2444e135376"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4722EM-Hypnogram.edf", "29145efc5b90863aae5a3f9bb71e49fffb18aabf1444a623606f9f8b773b34bd"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4732EJ-Hypnogram.edf", "b0180b2a43ad1d8be372ba18dffdfe13f1c1767bbda734f83f9dff53d78a637a"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4742EC-Hypnogram.edf", "93648f89f3a85afc7b7cdcf2ac538ebd277a9f96be8efab40bc23a6af0b7297a"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4752EM-Hypnogram.edf", "20ceec1da858775339d575c0911dfb86d03d3ad3545dd22e51a1cff9f19041e8"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4762EG-Hypnogram.edf", "34b43d5bd6db89a9b8cc4501dea7af5521bd5448da7beb7df9a4689530977a6a"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4772GC-Hypnogram.edf", "e05f7cdb7ce0887c1925c282680179ab778963c7fbe9d50f14db6fd30fd88885"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4802GV-Hypnogram.edf", "dbb649127c4ebf57ed7413f22a53dff642c01d028285a48e76f9ea1509d2e2f7"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4812GV-Hypnogram.edf", "61790f8b92be81685cb6d695e509eeebb7f37538057093dfd2e5c8dcfc872038"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-cassette/SC4822GC-Hypnogram.edf", "b97ecb2e02f9fb54a0771fbb9dab30a04921e7d22e4fad0b4ddef6324f1f0065"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7011JP-Hypnogram.edf", "e4c8dcc87611e3daa559f633b43d51b47e0ba6ad1f246fc9af3327e4e4e885a8"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7012JP-Hypnogram.edf", "2cd9af7165ece34cfe1521b9f8ea7a94a7b96ee287f52705d5cda3d379f53a99"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7021JM-Hypnogram.edf", "69d42fe5921a043fdcf4e1173e1e8699216349e53a3b6c09076a5106098c95e2"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7022JM-Hypnogram.edf", "0eaf4efecb6cd0021f004cfddf32d0d50e181e1406536181c7d861b32667856f"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7041JO-Hypnogram.edf", "27b5959781c5a5c1565dbfb22264adb51a73c80c46df55e261be15a8b4ea090d"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7042JO-Hypnogram.edf", "a6c4bc35cdb8ea9efc89ca3c42d6a4b49e57d86d4996b9257d8d1f0b6c2aab99"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7051JA-Hypnogram.edf", "cb40ce456446d0ddd43654358dd0a01e166377ce15d58cd0786315dc87dc9306"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7052JA-Hypnogram.edf", "39ca2bea19bd01a6704f71840834818124f413c46245ef65f74ef9ccc4c0df59"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7061JR-Hypnogram.edf", "3e7056932ac7857e6a372458ec2ed1aea1c871bd614f121d6d92d5aae3c24a09"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7062JR-Hypnogram.edf", "0b092268ba6227edc1d316f5b7073ba0cf67c9d9eb08b272bc1e9e2effa94a22"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7071JA-Hypnogram.edf", "c04fa7ed07a41800e8cf7a98957682a88101638a51ab25194a1573b4d48be342"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7072JA-Hypnogram.edf", "c42edc154de857b12e4841d90050eaa4b0905fb3cd442cacaaa6f276945eb72c"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7081JW-Hypnogram.edf", "63a6c23440c6f5352d89380d308bf52845922442d42e742768910e09e8d69192"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7082JW-Hypnogram.edf", "a89bb55a2b24a5e54d1fc5ff0cbca14d3d69d1cdd5b8addc4879bea74dbd772e"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7091JE-Hypnogram.edf", "17bb12dd004db189a65debbded5588f6b443579c2b6d913701ae3e875707a347"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7092JE-Hypnogram.edf", "3cb270c93e5178495073f8de4cd20a23c80edd596367682a49490de43b503258"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7101JE-Hypnogram.edf", "63c253c3cf3d594680c7e44806f97206d83e60376c35b34579d6ec6bf1f04304"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7102JE-Hypnogram.edf", "60012aae41b80bddd6026ca0b37f90bc7544f502322fd626e393eb1c76df855c"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7111JE-Hypnogram.edf", "73b27b451d69603f60fe4148c57285060b977c66937d3dec7b6c9139a2808e27"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7112JE-Hypnogram.edf", "13da1f93939747e7eb30fda42c1db412dd072e72dbc70a4e4cd91ebe0b45a449"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7121JE-Hypnogram.edf", "e41f000270864e8772cb89056753c2f5297241e058784cbb7767bfc7a5636422"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7122JE-Hypnogram.edf", "540dcc6d09b1c5a2801a2cb7a5617564adc5460cd4ffb9053b8cff642f1bc675"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7131JR-Hypnogram.edf", "7cb0e38ef4de3ae8189eaa07469849a643f9fffda16d6b88328ae3f401ab94a5"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7132JR-Hypnogram.edf", "6416560aabed4763c863aed96c9c40ef994931060db89cb58fdd955c35777c1d"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7141JE-Hypnogram.edf", "0c6b46e873a6294b975b5315f60bc0734de46468c224404dbc63802cf4f25de1"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7142JE-Hypnogram.edf", "9c4b1e7312079351777e783dde164554f5703372907858eef3c6bd91290088a9"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7151JA-Hypnogram.edf", "6186634d5ac303612c080414cfd19052466a34f38f1bbceca22562206c192f59"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7152JA-Hypnogram.edf", "93388e1505d93ba6c260729fdf32ef705aa7b3497d1eaa13896e4593381ef3d2"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7161JM-Hypnogram.edf", "e86497d62bad22767d969b3c5c533883baacfeb40bc2a64a92688871a1687240"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7162JM-Hypnogram.edf", "068fe6ef03b26a1df9736cf3b6f887a149e0549ccddc78e556c800036c420e11"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7171JA-Hypnogram.edf", "d4ea82295a217bd8dc2b899c2f1ca0ad9595a0094102681c7482d807d32fd80d"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7172JA-Hypnogram.edf", "bb5c81cb601fd37627b46ecd566d728a64a0146f03578d1f8dcbf24cd93e0543"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7181JR-Hypnogram.edf", "2d585f954cd07ba2888ccaa0b6c37c487aade838dd264382f22d7f005f3c55ef"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7182JR-Hypnogram.edf", "7ecbf8614a553cab7495281762e753ffc1f617a9012eaac87c03c62a76323d34"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7191JR-Hypnogram.edf", "3c2e3118de413f4b89ce4d368b5aba1213adae4d06e72b2a515d9a882b3eb44e"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7192JR-Hypnogram.edf", "5beb0645533fa7c14e31cc36245aa545e2c0237602f9f2c43470952d49026ec8"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7201JO-Hypnogram.edf", "fa090a2f3d17c43f237f909c0f4722445cc10a50fbd3339a18697452b5a5e948"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7202JO-Hypnogram.edf", "a9dded93d049a728293d9b98a2608fe883ae58b23ea42909b3637236aca7fbe8"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7211JJ-Hypnogram.edf", "b3c07dd57378d9158bd303d13f4e63ac1aa4c71b2881b13b87210cd87c3b6e99"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7212JJ-Hypnogram.edf", "dad4cd17ab88f828314c26fb3a6e38ad0fab6852ed285ac1dcb0ceacca78cf12"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7221JA-Hypnogram.edf", "8e84e893e64d03641db18bd7ed68983f2e1f16dbdc0df8e26aa19c96b654d754"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7222JA-Hypnogram.edf", "8bdab9a9248b5db4d1f59ebb3c39c6c813d0db3ada26ced163c600d86ed06e9e"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7241JO-Hypnogram.edf", "272429278d9ccd487f085385dc22bad7ddbe8e052116db7d45d812d6c6a2326c"),
    ("https://physionet-open.s3.amazonaws.com/sleep-edfx/1.0.0/sleep-telemetry/ST7242JO-Hypnogram.edf", "575198bc383377cc1d190d48744dfde43802892c903f7ff498e56d5fa0c99442"),
]

import json, os, random, re

NMAX = 10 ** 6

def bouts(path):
    """Completed bouts, in 30 s epochs, between the first and last sleep epoch."""
    raw = open(path, "rb").read()
    raw = raw[int(raw[184:192]):]
    seq = []
    for on, dur, lab in re.findall(rb"\+([\d.]+)\x15([\d.]+)\x14([^\x14\x00]+)\x14", raw):
        s = lab.decode().split()[-1]
        c = {"W": "W", "R": "R", "1": "N", "2": "N", "3": "N", "4": "N"}.get(s, "?")
        if s == "time":  # movement time: keep the previous state
            c = seq[-1] if seq else "?"
        seq += [c] * int(round(float(dur) / 30))
    sl = [i for i, c in enumerate(seq) if c in "NR"]
    runs = []
    for c in seq[sl[0]:sl[-1] + 1]:
        if runs and runs[-1][0] == c:
            runs[-1][1] += 1
        else:
            runs.append([c, 1])
    out = {"N": [], "R": [], "W": []}
    for i, (c, n) in enumerate(runs[:-1]):  # last run is cut by the trim
        if c != "?" and runs[i + 1][0] != "?" and (i == 0 or runs[i - 1][0] != "?"):
            out[c].append(min(n, NMAX))
    return out

def exits(x, a, b):
    """(exits, minutes at risk) for durations x (epochs) between a and b minutes."""
    return sum(2 * a < v <= 2 * b for v in x), sum(min(max(v - 2 * a, 0), 2 * (b - a)) for v in x) / 2

def ratio(rows):
    e1, r1, e2, r2 = (sum(c) for c in zip(*rows))
    return (e2 / r2) / (e1 / r1) if e1 and r2 else float("nan")

def result(P, c, rng):
    """Exit rate at 15-60 min over exit rate at 2-15 min; CI resamples people, not bouts."""
    rows = [exits(b[c], 2, 15) + exits(b[c], 15, 60) for b in P]
    t = [sum(v) for v in zip(*rows)]
    boot = sorted(ratio([rows[rng.randrange(len(rows))] for _ in rows]) for _ in range(4000))
    return {"early_exits": t[0], "late_exits": t[2], "early_per_min": round(t[0] / t[1], 4),
            "late_per_min": round(t[2] / t[3], 4), "ratio": round(ratio(rows), 2),
            "ratio_ci": [round(boot[100], 2), round(boot[3899], 2)]}

rng = random.Random(0)
out = {}
for name, tag in (("cassette_night2", "SC"), ("telemetry", "ST")):
    people = {}
    for u, _ in DATA:
        f = os.path.basename(u)
        if f.startswith(tag):
            p = people.setdefault(f[:5], {"N": [], "R": [], "W": []})
            for c, v in bouts("data/" + f).items():
                p[c] += v
    P = list(people.values())
    out[name] = {"people": len(P), "REM": result(P, "R", rng), "NREM": result(P, "N", rng)}
print(json.dumps(out))
