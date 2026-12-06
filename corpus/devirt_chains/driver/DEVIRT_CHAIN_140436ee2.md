# Devirtualized pseudocode — chain driver_140436ee2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x140436ee2` |
| seed | `0xf6b4c669cdeb1229` |
| insns_emulated | `1858` |
| expected_insns | `1797` |
| halt_reason | `top_level_ret` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14038fd53` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1638 |
| raw mem_writes | 1967 |
| stmts after lifting | 3605 |
| constant-only writes before fold | 1749 |
| constant-only writes after fold  | 1749 |
| byte-stores coalesced | 195 |
| stmts killed by DCE | 1370 |
| CSE duplicate RHS avoided | 18 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.12 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001ff070
   rip = 0x0
```

## CSE common sub-expressions

```
    t1 = (v3898 ^ v3896)
    t2 = (v3900 * v3896)
    t3 = (v3911 >> 0x3c)
    t4 = (v3920 >> 0x20)
    t5 = (v3922 >> (zext<64>(extract<7:0>(v3913)) & 0x3f))
    t6 = (v3929 ^ v3907)
    t7 = (v3936 * v3896)
    t8 = (v3949 ^ v3947)
    t9 = (v3951 * v3947)
   t10 = (v3962 >> 0x3c)
   t11 = (v3971 >> 0x20)
   t12 = (v3973 >> (zext<64>(extract<7:0>(v3964)) & 0x3f))
   t13 = (v3980 ^ v3958)
   t14 = (v3987 * v3947)
   t15 = (v3994 ^ v3943)
   t16 = (v4007 ^ v4005)
   t17 = (v4009 * v4005)
   t18 = (v4020 >> 0x3c)
   t19 = (v4029 >> 0x20)
   t20 = (v4031 >> (zext<64>(extract<7:0>(v4022)) & 0x3f))
   t21 = (v4045 ^ v3998)
   t22 = (v4038 ^ v4016)
   t23 = (v4054 * v4005)
   t24 = (v4061 ^ v3943)
   t25 = (v4072 ^ v4065)
   t26 = (v4074 | v4047)
   t27 = concat(extract<63:8>(v4138), ((v4143 == 1) ? 0x1 : 0x0))
   t28 = (v4149 ^ v4147)
   t29 = (v4151 * v4147)
   t30 = (v4162 >> 0x3c)
   t31 = (v4171 >> 0x20)
   t32 = (v4173 >> (zext<64>(extract<7:0>(v4164)) & 0x3f))
   t33 = (v4180 ^ v4158)
   t34 = (v4187 * v4147)
   t35 = concat(extract<63:8>(v4138), (((v4143 == 1) ? 0x1 : 0x0) & 0x1))
   t36 = (v4194 ^ v3943)
   t37 = concat(0x0, ((v4220 == 1) ? 0x1 : 0x0))
   t38 = zext<?>(v4227)
   t39 = zext<?>(v4230)
   t40 = (v3894 ^ v4251)
   t41 = (v4253 * v4251)
   t42 = (v4264 >> 0x3c)
   t43 = (v4273 >> 0x20)
   t44 = (v4275 >> (zext<64>(extract<7:0>(v4266)) & 0x3f))
   t45 = (v4282 ^ v4260)
   t46 = (v4289 * v4251)
   t47 = (v4296 ^ v3943)
   t48 = (v4334 - v4307)
   t49 = (v4336 - v4134)
   t50 = (v4363 + v4355)
   t51 = (v4365 * v4238)
   t52 = (v4134 + v4373)
   t53 = (v4489 + v4502)
   t54 = (v4512 - v4504)
   t55 = concat(extract<63:8>(v4691), 0x0)
   t56 = (v4326 - v4813)
   t57 = (v4825 + v4817)
   t58 = (v4827 * v4835)
   t59 = (v4852 | v4811)
   t60 = (v4881 | v4863)
   t61 = (v5019 * v4854)
   t62 = (v5039 - v5035)
   t63 = (v5055 + v5047)
   t64 = (v5047 + v4982)
   t65 = (v5081 - v4373)
   t66 = (v5089 - v5097)
   t67 = (v5107 + v5099)
   t68 = (v5119 + v4489)
   t69 = (v5127 + v5097)
   t70 = (v5135 + v5149)
   t71 = (v4901 * v5169)
   t72 = (v5175 * v5171)
   t73 = (v5177 + v2822)
   t74 = (v5065 - v5191)
   t75 = (v5203 + v5195)
   t76 = (v5171 * v5232)
   t77 = (v5234 + v5228)
   t78 = (v5246 + v5181)
   t79 = (v5035 + v4993)
   t80 = (v5333 + v5191)
   t81 = (v5349 + v5341)
   t82 = (v5400 + v4837)
   t83 = (v5443 * v4854)
   t84 = (v5437 - v5451)
   t85 = (v5455 + v5463)
   t86 = (v5465 + 0xcb920)
   t87 = (v5485 + v5451)
   t88 = (v5493 + v5481)
   t89 = (v5509 + v5501)
   t90 = (v5511 + v5167)
   t91 = (v5590 * v5562)
   t92 = zext<?>(v5598)
   t93 = zext<?>(v5601)
   t94 = zext<?>(v5609)
   t95 = zext<?>(v5612)
   t96 = (v5620 >> 0x16)
   t97 = zext<?>(v5640)
   t98 = zext<?>(v5643)
   t99 = zext<?>(v5659)
  t100 = zext<?>(v5668)
  t101 = (v5660 << 0x16)
  t102 = (v5613 | v5676)
  t103 = (v5690 >> 0x2c)
  t104 = zext<?>(v5707)
  t105 = (v5708 << 0x2c)
  t106 = (v5725 & v5683)
  t107 = (v5727 | v5718)
  t108 = concat(0x0, (((~(v5765) & ~(v5769)) == 1) ? 0x1 : 0x0))
  t109 = (v5773 ^ v5716)
  t110 = (v5837 + v5775)
  t111 = (v6084 - v5741)
  t112 = (v6086 * v5771)
  t113 = zext<?>(v6395)
  t114 = zext<?>(v6398)
  t115 = (v6440 * v6399)
  t116 = (v6624 - v6631)
  t117 = (v6647 + v6639)
  t118 = concat(0xe89e4b0fe20196, (((~(v6665) & ~(v6669)) == 1) ? 0x1 : 0x0))
  t119 = (v6679 ^ v6677)
  t120 = (v6681 * v6677)
  t121 = (v6692 >> 0x3c)
  t122 = (v6701 >> 0x20)
  t123 = (v6703 >> (zext<64>(extract<7:0>(v6694)) & 0x3f))
  t124 = (v6710 ^ v6688)
  t125 = (v6717 * v6677)
  t126 = (v6730 ^ v6728)
  t127 = (v6732 * v6728)
  t128 = (v6743 >> 0x3c)
  t129 = (v6752 >> 0x20)
  t130 = (v6754 >> (zext<64>(extract<7:0>(v6745)) & 0x3f))
  t131 = (v6761 ^ v6739)
  t132 = (v6768 * v6728)
  t133 = (v6775 ^ v6724)
  t134 = (v6788 ^ v6786)
  t135 = (v6790 * v6786)
  t136 = (v6801 >> 0x3c)
  t137 = (v6810 >> 0x20)
  t138 = (v6812 >> (zext<64>(extract<7:0>(v6803)) & 0x3f))
  t139 = (v6826 ^ v6779)
  t140 = (v6819 ^ v6797)
  t141 = (v6835 * v6786)
  t142 = (v6842 ^ v6724)
  t143 = (v6853 ^ v6846)
  t144 = zext<?>(v6862)
  t145 = concat(extract<63:8>(v6863), (extract<7:0>(v5716) & (((~(v6665) & ~(v6669)) == 1) ? 0x1 : 0x0)))
  t146 = (v6893 - v6874)
  t147 = zext<?>(v6904)
  t148 = (v6895 * v6905)
  t149 = (v6855 | v6828)
  t150 = concat(extract<63:8>(v6922), ((v6927 == 1) ? 0x1 : 0x0))
  t151 = (v6933 ^ v6931)
  t152 = (v6935 * v6931)
  t153 = (v6946 >> 0x3c)
  t154 = (v6955 >> 0x20)
  t155 = (v6957 >> (zext<64>(extract<7:0>(v6948)) & 0x3f))
  t156 = (v6964 ^ v6942)
  t157 = (v6971 * v6931)
  t158 = concat(extract<63:8>(v6922), (((v6927 == 1) ? 0x1 : 0x0) & (((~(v6665) & ~(v6669)) == 1) ? 0x1 : 0x0)))
  t159 = (v6978 ^ v6724)
  t160 = concat(0x0, ((v7004 == 1) ? 0x1 : 0x0))
  t161 = zext<?>(v7011)
  t162 = zext<?>(v7014)
  t163 = (v6675 ^ v7035)
  t164 = (v7037 * v7035)
  t165 = (v7048 >> 0x3c)
  t166 = (v7057 >> 0x20)
  t167 = (v7059 >> (zext<64>(extract<7:0>(v7050)) & 0x3f))
  t168 = (v7066 ^ v7044)
  t169 = (v7073 * v7035)
  t170 = (v7080 ^ v6724)
  t171 = (v7118 - v7091)
  t172 = (v7120 - v6918)
  t173 = (v7147 + v7139)
  t174 = (v7149 * v7022)
  t175 = concat(0x0, (((~(v7176) & ~(v7180)) == 1) ? 0x1 : 0x0))
  t176 = (v6918 + v7157)
  t177 = (v7273 + v7286)
  t178 = (v7296 - v7288)
  t179 = zext<?>(v7453)
  t180 = concat(extract<63:8>(v7454), (extract<7:0>(v7182) & (((~(v7176) & ~(v7180)) == 1) ? 0x1 : 0x0)))
  t181 = zext<?>(v7464)
  t182 = (v7306 * v7465)
  t183 = concat(extract<63:8>(v7478), 0x0)
  t184 = (v7590 * v7598)
  t185 = (v7110 - v7600)
  t186 = (v7612 + v7604)
  t187 = (v7614 * v7622)
  t188 = (v7639 | v7598)
  t189 = (v7668 | v7650)
  t190 = (v7776 ^ v7778)
  t191 = (v7787 ^ v7778)
  t192 = (v7789 - v7780)
  t193 = (v7804 + v7796)
  t194 = (v7806 * v7641)
  t195 = (v7241 - v7780)
  t196 = (v7826 - v7822)
  t197 = (v7842 + v7834)
  t198 = (v7834 + v7769)
  t199 = (v7769 - v6874)
  t200 = (v7860 - v6918)
  t201 = (v7868 - v7157)
  t202 = (v7876 - v7884)
  t203 = (v7894 + v7886)
  t204 = (v7904 + v7814)
  t205 = (v7906 + v7273)
  t206 = (v7914 + v7884)
  t207 = (v7922 + v7936)
  t208 = (v7688 * v7956)
  t209 = (v7962 * v7958)
  t210 = (v7964 + v5592)
  t211 = (v7844 * v7976)
  t212 = (v7852 - v7978)
  t213 = (v7990 + v7982)
  t214 = (v8013 * v7956)
  t215 = (v7958 * v8019)
  t216 = (v8021 + v8015)
  t217 = (v8025 * v8006)
  t218 = (v8033 + v7968)
  t219 = (v7822 + v7780)
  t220 = (v8120 + v7978)
  t221 = (v8136 + v8128)
  t222 = (v7814 + v8167)
  t223 = (v8169 + v7600)
  t224 = (v8185 + v8177)
  t225 = (v8187 + v7624)
  t226 = (v8214 * v8216)
  t227 = (v8216 * v8222)
  t228 = (v8228 + v8224)
  t229 = (v8230 * v7641)
  t230 = (v8224 - v8238)
  t231 = (v8242 + v8250)
  t232 = (v8252 + 0xcb920)
  t233 = (v8260 * v8006)
  t234 = (v8218 + v8167)
  t235 = (v8272 + v8238)
  t236 = (v8280 + v8268)
  t237 = (v8296 + v8288)
  t238 = (v8298 + v7954)
  t239 = (v8165 + v8326)
  t240 = zext<?>(v8352)
  t241 = zext<?>(v8413)
  t242 = zext<?>(v8474)
  t243 = zext<?>(v8565)
  t244 = zext<?>(v8626)
  t245 = zext<?>(v8657)
  t246 = zext<?>(v8688)
  t247 = zext<?>(v8809)
  t248 = zext<?>(v8870)
  t249 = zext<?>(v8961)
  t250 = zext<?>(v9022)
  t251 = zext<?>(v9113)
  t252 = (v8332 + v8326)
  t253 = (v9136 & 0xfffffffffffffff0)
  t254 = (v9147 - 0x8)
  t255 = (v9166 + v9164)
  t256 = (v9187 + v9164)
  t257 = (v9168 + 0x140003dc3)
  t258 = (v9216 + v9208)
  t259 = (v9154 - 0x8)
  t260 = (v9228 - 0xa8)
  t261 = (v9278 * v9250)
  t262 = zext<?>(v9286)
  t263 = zext<?>(v9289)
  t264 = zext<?>(v9297)
  t265 = zext<?>(v9300)
  t266 = (v9308 >> 0x16)
  t267 = zext<?>(v9328)
  t268 = zext<?>(v9331)
  t269 = zext<?>(v9347)
  t270 = zext<?>(v9356)
  t271 = (v9348 << 0x16)
  t272 = (v9301 | v9364)
  t273 = (v9378 >> 0x2c)
  t274 = zext<?>(v9395)
  t275 = (v9396 << 0x2c)
  t276 = (v9413 & v9371)
  t277 = (v9415 | v9406)
  t278 = concat(0x0, (((~(v9453) & ~(v9457)) == 1) ? 0x1 : 0x0))
  t279 = (v9461 ^ v9404)
  t280 = (v9525 + v9463)
  t281 = (0xffffffffffffff58 + v9240)
  t282 = (v9772 - v9429)
  t283 = (v9774 * v9459)
  t284 = zext<?>(v10083)
  t285 = zext<?>(v10086)
  t286 = (v10128 * v10087)
  t287 = (v10312 - v10319)
  t288 = (v10335 + v10327)
  t289 = concat(0xe89e4b0fe20196, (((~(v10353) & ~(v10357)) == 1) ? 0x1 : 0x0))
  t290 = (v10367 ^ v10365)
  t291 = (v10369 * v10365)
  t292 = (v10380 >> 0x3c)
  t293 = (v10389 >> 0x20)
  t294 = (v10391 >> (zext<64>(extract<7:0>(v10382)) & 0x3f))
  t295 = (v10398 ^ v10376)
  t296 = (v10405 * v10365)
  t297 = (v10418 ^ v10416)
  t298 = (v10420 * v10416)
  t299 = (v10431 >> 0x3c)
  t300 = (v10440 >> 0x20)
  t301 = (v10442 >> (zext<64>(extract<7:0>(v10433)) & 0x3f))
  t302 = (v10449 ^ v10427)
  t303 = (v10456 * v10416)
  t304 = (v10463 ^ v10412)
  t305 = (v10476 ^ v10474)
  t306 = (v10478 * v10474)
  t307 = (v10489 >> 0x3c)
  t308 = (v10498 >> 0x20)
  t309 = (v10500 >> (zext<64>(extract<7:0>(v10491)) & 0x3f))
  t310 = (v10514 ^ v10467)
  t311 = (v10507 ^ v10485)
  t312 = (v10523 * v10474)
  t313 = (v10530 ^ v10412)
  t314 = (v10541 ^ v10534)
  t315 = zext<?>(v10550)
  t316 = concat(extract<63:8>(v10551), (extract<7:0>(v9404) & (((~(v10353) & ~(v10357)) == 1) ? 0x1 : 0x0)))
  t317 = (v10581 - v10562)
  t318 = zext<?>(v10592)
  t319 = (v10583 * v10593)
  t320 = (v10543 | v10516)
  t321 = concat(extract<63:8>(v10610), ((v10615 == 1) ? 0x1 : 0x0))
  t322 = (v10621 ^ v10619)
  t323 = (v10623 * v10619)
  t324 = (v10634 >> 0x3c)
  t325 = (v10643 >> 0x20)
  t326 = (v10645 >> (zext<64>(extract<7:0>(v10636)) & 0x3f))
  t327 = (v10652 ^ v10630)
  t328 = (v10659 * v10619)
  t329 = concat(extract<63:8>(v10610), (((v10615 == 1) ? 0x1 : 0x0) & (((~(v10353) & ~(v10357)) == 1) ? 0x1 : 0x0)))
  t330 = (v10666 ^ v10412)
  t331 = concat(0x0, ((v10692 == 1) ? 0x1 : 0x0))
  t332 = zext<?>(v10699)
  t333 = zext<?>(v10702)
  t334 = (v10363 ^ v10723)
  t335 = (v10725 * v10723)
  t336 = (v10736 >> 0x3c)
  t337 = (v10745 >> 0x20)
  t338 = (v10747 >> (zext<64>(extract<7:0>(v10738)) & 0x3f))
  t339 = (v10754 ^ v10732)
  t340 = (v10761 * v10723)
  t341 = (v10768 ^ v10412)
  t342 = (v10806 - v10779)
  t343 = (v10808 - v10606)
  t344 = (v10835 + v10827)
  t345 = (v10837 * v10710)
  t346 = concat(0x0, (((~(v10864) & ~(v10868)) == 1) ? 0x1 : 0x0))
  t347 = (v10606 + v10845)
  t348 = (v10961 + v10974)
  t349 = (v10984 - v10976)
  t350 = zext<?>(v11141)
  t351 = concat(extract<63:8>(v11142), (extract<7:0>(v10870) & (((~(v10864) & ~(v10868)) == 1) ? 0x1 : 0x0)))
  t352 = zext<?>(v11152)
  t353 = (v10994 * v11153)
  t354 = concat(extract<63:8>(v11166), 0x0)
  t355 = (v11278 * v11286)
  t356 = (v10798 - v11288)
  t357 = (v11300 + v11292)
  t358 = (v11302 * v11310)
  t359 = (v11327 | v11286)
  t360 = (v11356 | v11338)
  t361 = (v11464 ^ v11466)
  t362 = (v11475 ^ v11466)
  t363 = (v11477 - v11468)
  t364 = (v11492 + v11484)
  t365 = (v11494 * v11329)
  t366 = (v10929 - v11468)
  t367 = (v11514 - v11510)
  t368 = (v11530 + v11522)
  t369 = (v11522 + v11457)
  t370 = (v11457 - v10562)
  t371 = (v11548 - v10606)
  t372 = (v11556 - v10845)
  t373 = (v11564 - v11572)
  t374 = (v11582 + v11574)
  t375 = (v11592 + v11502)
  t376 = (v11594 + v10961)
  t377 = (v11602 + v11572)
  t378 = (v11610 + v11624)
  t379 = (v11376 * v11644)
  t380 = (v11650 * v11646)
  t381 = (v11652 + v9280)
  t382 = (v11532 * v11664)
  t383 = (v11540 - v11666)
  t384 = (v11678 + v11670)
  t385 = (v11701 * v11644)
  t386 = (v11646 * v11707)
  t387 = (v11709 + v11703)
  t388 = (v11713 * v11694)
  t389 = (v11721 + v11656)
  t390 = (v11510 + v11468)
  t391 = (v11808 + v11666)
  t392 = (v11824 + v11816)
  t393 = (v11502 + v11855)
  t394 = (v11857 + v11288)
  t395 = (v11873 + v11865)
  t396 = (v11875 + v11312)
  t397 = (v11902 * v11904)
  t398 = (v11904 * v11910)
  t399 = (v11916 + v11912)
  t400 = (v11918 * v11329)
  t401 = (v11912 - v11926)
  t402 = (v11930 + v11938)
  t403 = (v11940 + 0xcb920)
  t404 = (v11948 * v11694)
  t405 = (v11906 + v11855)
  t406 = (v11960 + v11926)
  t407 = (v11968 + v11956)
  t408 = (v11984 + v11976)
  t409 = (v11986 + v11642)
  t410 = (v9242 + 0xa8)
  t411 = (v12002 + 0x8)
  t412 = (v12014 - 0x8)
  t413 = (v12016 + 0x8)
  t414 = (0x1c0 + v12091)
  t415 = (v12092 + 0x8)
  t416 = extract<63:56>(v2048)
  t417 = extract<55:48>(v2048)
  t418 = extract<47:40>(v2048)
  t419 = extract<39:32>(v2048)
  t420 = extract<31:24>(v2048)
  t421 = extract<23:16>(v2048)
  t422 = extract<15:8>(v2048)
  t423 = extract<63:56>(v2050)
  t424 = extract<55:48>(v2050)
  t425 = extract<47:40>(v2050)
  t426 = extract<39:32>(v2050)
  t427 = extract<31:24>(v2050)
  t428 = extract<23:16>(v2050)
  t429 = extract<15:8>(v2050)
  t430 = extract<63:56>(v2054)
  t431 = extract<55:48>(v2054)
  t432 = extract<47:40>(v2054)
  t433 = extract<39:32>(v2054)
  t434 = extract<31:24>(v2054)
  t435 = extract<23:16>(v2054)
  t436 = extract<15:8>(v2054)
  t437 = extract<63:56>(v2058)
  t438 = extract<55:48>(v2058)
  t439 = extract<47:40>(v2058)
  t440 = extract<39:32>(v2058)
  t441 = extract<31:24>(v2058)
  t442 = extract<23:16>(v2058)
  t443 = extract<15:8>(v2058)
  t444 = extract<63:56>(v2056)
  t445 = extract<55:48>(v2056)
  t446 = extract<47:40>(v2056)
  t447 = extract<39:32>(v2056)
  t448 = extract<31:24>(v2056)
  t449 = extract<23:16>(v2056)
  t450 = extract<15:8>(v2056)
  t451 = extract<63:56>(v2051)
  t452 = extract<55:48>(v2051)
  t453 = extract<47:40>(v2051)
  t454 = extract<39:32>(v2051)
  t455 = extract<31:24>(v2051)
  t456 = extract<23:16>(v2051)
  t457 = extract<15:8>(v2051)
  t458 = extract<63:56>(v2053)
  t459 = extract<55:48>(v2053)
  t460 = extract<47:40>(v2053)
  t461 = extract<39:32>(v2053)
  t462 = extract<31:24>(v2053)
  t463 = extract<23:16>(v2053)
  t464 = extract<15:8>(v2053)
  t465 = extract<63:56>(v2055)
  t466 = extract<55:48>(v2055)
  t467 = extract<47:40>(v2055)
  t468 = extract<39:32>(v2055)
  t469 = extract<31:24>(v2055)
  t470 = extract<23:16>(v2055)
  t471 = extract<15:8>(v2055)
  t472 = extract<63:56>(v2057)
  t473 = extract<55:48>(v2057)
  t474 = extract<47:40>(v2057)
  t475 = extract<39:32>(v2057)
  t476 = extract<31:24>(v2057)
  t477 = extract<23:16>(v2057)
  t478 = extract<15:8>(v2057)
  t479 = extract<63:56>(v2403)
  t480 = extract<55:48>(v2403)
  t481 = extract<47:40>(v2403)
  t482 = extract<39:32>(v2403)
  t483 = extract<31:24>(v2403)
  t484 = extract<23:16>(v2403)
  t485 = extract<15:8>(v2403)
  t486 = extract<63:56>(v2059)
  t487 = extract<55:48>(v2059)
  t488 = extract<47:40>(v2059)
  t489 = extract<39:32>(v2059)
  t490 = extract<31:24>(v2059)
  t491 = extract<23:16>(v2059)
  t492 = extract<15:8>(v2059)
  t493 = extract<63:56>(v2049)
  t494 = extract<55:48>(v2049)
  t495 = extract<47:40>(v2049)
  t496 = extract<39:32>(v2049)
  t497 = extract<31:24>(v2049)
  t498 = extract<23:16>(v2049)
  t499 = extract<15:8>(v2049)
  t500 = (v4205 - v4212)
  t501 = (((v4143 == 1) ? 0x1 : 0x0) & 0x1)
  t502 = zext<?>(v4226)
  t503 = (extract<31:0>(v4224) & v4227)
  t504 = extract<63:56>(v4231)
  t505 = extract<55:48>(v4231)
  t506 = extract<47:40>(v4231)
  t507 = extract<39:32>(v4231)
  t508 = extract<31:24>(v4230)
  t509 = extract<23:16>(v4230)
  t510 = extract<15:8>(v4230)
  t511 = extract<63:56>(v4373)
  t512 = extract<55:48>(v4373)
  t513 = extract<47:40>(v4373)
  t514 = extract<39:32>(v4373)
  t515 = extract<31:24>(v4373)
  t516 = extract<23:16>(v4373)
  t517 = extract<15:8>(v4373)
  t518 = extract<63:56>(v4489)
  t519 = extract<55:48>(v4489)
  t520 = extract<47:40>(v4489)
  t521 = extract<39:32>(v4489)
  t522 = extract<31:24>(v4489)
  t523 = extract<23:16>(v4489)
  t524 = extract<15:8>(v4489)
  t525 = extract<63:56>(v4691)
  t526 = extract<55:48>(v4691)
  t527 = extract<47:40>(v4691)
  t528 = extract<39:32>(v4691)
  t529 = extract<31:24>(v4691)
  t530 = extract<23:16>(v4691)
  t531 = extract<15:8>(v4691)
  t532 = extract<63:56>(v4837)
  t533 = extract<55:48>(v4837)
  t534 = extract<47:40>(v4837)
  t535 = extract<39:32>(v4837)
  t536 = extract<31:24>(v4837)
  t537 = extract<23:16>(v4837)
  t538 = extract<15:8>(v4837)
  t539 = extract<63:56>(v4854)
  t540 = extract<55:48>(v4854)
  t541 = extract<47:40>(v4854)
  t542 = extract<39:32>(v4854)
  t543 = extract<31:24>(v4854)
  t544 = extract<23:16>(v4854)
  t545 = extract<15:8>(v4854)
  t546 = extract<63:56>(v5167)
  t547 = extract<55:48>(v5167)
  t548 = extract<47:40>(v5167)
  t549 = extract<39:32>(v5167)
  t550 = extract<31:24>(v5167)
  t551 = extract<23:16>(v5167)
  t552 = extract<15:8>(v5167)
  t553 = extract<63:56>(v5250)
  t554 = extract<55:48>(v5250)
  t555 = extract<47:40>(v5250)
  t556 = extract<39:32>(v5250)
  t557 = extract<31:24>(v5250)
  t558 = extract<23:16>(v5250)
  t559 = extract<15:8>(v5250)
  t560 = extract<63:56>(v5359)
  t561 = extract<55:48>(v5359)
  t562 = extract<47:40>(v5359)
  t563 = extract<39:32>(v5359)
  t564 = extract<31:24>(v5359)
  t565 = extract<23:16>(v5359)
  t566 = extract<15:8>(v5359)
  t567 = extract<63:56>(v5408)
  t568 = extract<55:48>(v5408)
  t569 = extract<47:40>(v5408)
  t570 = extract<39:32>(v5408)
  t571 = extract<31:24>(v5408)
  t572 = extract<23:16>(v5408)
  t573 = extract<15:8>(v5408)
  t574 = extract<63:56>(v5535)
  t575 = extract<55:48>(v5535)
  t576 = extract<47:40>(v5535)
  t577 = extract<39:32>(v5535)
  t578 = extract<31:24>(v5535)
  t579 = extract<23:16>(v5535)
  t580 = extract<15:8>(v5535)
  t581 = extract<63:56>(v5562)
  t582 = extract<55:48>(v5562)
  t583 = extract<47:40>(v5562)
  t584 = extract<39:32>(v5562)
  t585 = extract<31:24>(v5562)
  t586 = extract<23:16>(v5562)
  t587 = extract<15:8>(v5562)
  t588 = extract<31:0>(v5592)
  t589 = (v5598 & 0x3fffff)
  t590 = extract<31:0>((0x60 + v5592))
  t591 = (v5609 & 0x3fffff)
  t592 = extract<63:56>(v5592)
  t593 = extract<55:48>(v5592)
  t594 = extract<47:40>(v5592)
  t595 = extract<39:32>(v5592)
  t596 = extract<31:24>(v5592)
  t597 = extract<23:16>(v5592)
  t598 = extract<15:8>(v5592)
  t599 = extract<31:0>(v5633)
  t600 = (v5640 & 0x3fffff)
  t601 = (v5612 - v5601)
  t602 = (extract<31:0>(v5633) + zext<?>(v5653))
  t603 = (0x3fffff & v5659)
  t604 = (v5668 - v5643)
  t605 = (extract<31:0>(v5692) + zext<?>(v5701))
  t606 = extract<63:56>(v5734)
  t607 = extract<55:48>(v5734)
  t608 = extract<47:40>(v5734)
  t609 = extract<39:32>(v5734)
  t610 = extract<31:24>(v5734)
  t611 = extract<23:16>(v5734)
  t612 = extract<15:8>(v5734)
  t613 = (v5716 - v5754)
  t614 = extract<63:56>(v5839)
  t615 = extract<55:48>(v5839)
  t616 = extract<47:40>(v5839)
  t617 = extract<39:32>(v5839)
  t618 = extract<31:24>(v5839)
  t619 = extract<23:16>(v5839)
  t620 = extract<15:8>(v5839)
  t621 = extract<63:56>(v6094)
  t622 = extract<55:48>(v6094)
  t623 = extract<47:40>(v6094)
  t624 = extract<39:32>(v6094)
  t625 = extract<31:24>(v6094)
  t626 = extract<23:16>(v6094)
  t627 = extract<15:8>(v6094)
  t628 = extract<31:0>(v5716)
  t629 = (v6395 & extract<31:0>(v5771))
  t630 = extract<63:56>(v6399)
  t631 = extract<55:48>(v6399)
  t632 = extract<47:40>(v6399)
  t633 = extract<39:32>(v6399)
  t634 = extract<31:24>(v6398)
  t635 = extract<23:16>(v6398)
  t636 = extract<15:8>(v6398)
  t637 = (v5716 - v6661)
  t638 = extract<63:56>(v6874)
  t639 = extract<55:48>(v6874)
  t640 = extract<47:40>(v6874)
  t641 = extract<39:32>(v6874)
  t642 = extract<31:24>(v6874)
  t643 = extract<23:16>(v6874)
  t644 = extract<15:8>(v6874)
  t645 = (extract<7:0>(v5716) & (((~(v6665) & ~(v6669)) == 1) ? 0x1 : 0x0))
  t646 = zext<?>(v6903)
  t647 = extract<63:56>(v6905)
  t648 = extract<55:48>(v6905)
  t649 = extract<47:40>(v6905)
  t650 = extract<39:32>(v6905)
  t651 = extract<31:24>(v6904)
  t652 = extract<23:16>(v6904)
  t653 = extract<15:8>(v6904)
  t654 = (v6989 - v6996)
  t655 = (((v6927 == 1) ? 0x1 : 0x0) & (((~(v6665) & ~(v6669)) == 1) ? 0x1 : 0x0))
  t656 = zext<?>(v7010)
  t657 = (extract<31:0>(v7008) & v7011)
  t658 = extract<63:56>(v7015)
  t659 = extract<55:48>(v7015)
  t660 = extract<47:40>(v7015)
  t661 = extract<39:32>(v7015)
  t662 = extract<31:24>(v7014)
  t663 = extract<23:16>(v7014)
  t664 = extract<15:8>(v7014)
  t665 = extract<63:56>(v7091)
  t666 = extract<55:48>(v7091)
  t667 = extract<47:40>(v7091)
  t668 = extract<39:32>(v7091)
  t669 = extract<31:24>(v7091)
  t670 = extract<23:16>(v7091)
  t671 = extract<15:8>(v7091)
  t672 = extract<63:56>(v6918)
  t673 = extract<55:48>(v6918)
  t674 = extract<47:40>(v6918)
  t675 = extract<39:32>(v6918)
  t676 = extract<31:24>(v6918)
  t677 = extract<23:16>(v6918)
  t678 = extract<15:8>(v6918)
  t679 = extract<63:56>(v7157)
  t680 = extract<55:48>(v7157)
  t681 = extract<47:40>(v7157)
  t682 = extract<39:32>(v7157)
  t683 = extract<31:24>(v7157)
  t684 = extract<23:16>(v7157)
  t685 = extract<15:8>(v7157)
  t686 = (v5716 - v7172)
  t687 = extract<63:56>(v5716)
  t688 = extract<55:48>(v5716)
  t689 = extract<47:40>(v5716)
  t690 = extract<39:32>(v5716)
  t691 = extract<31:24>(v5716)
  t692 = extract<23:16>(v5716)
  t693 = extract<15:8>(v5716)
  t694 = extract<63:56>(v7256)
  t695 = extract<55:48>(v7256)
  t696 = extract<47:40>(v7256)
  t697 = extract<39:32>(v7256)
  t698 = extract<31:24>(v7256)
  t699 = extract<23:16>(v7256)
  t700 = extract<15:8>(v7256)
  t701 = extract<63:56>(v7273)
  t702 = extract<55:48>(v7273)
  t703 = extract<47:40>(v7273)
  t704 = extract<39:32>(v7273)
  t705 = extract<31:24>(v7273)
  t706 = extract<23:16>(v7273)
  t707 = extract<15:8>(v7273)
  t708 = extract<31:0>(v7182)
  t709 = (extract<7:0>(v7182) & (((~(v7176) & ~(v7180)) == 1) ? 0x1 : 0x0))
  t710 = zext<?>(v7463)
  t711 = extract<63:56>(v7465)
  t712 = extract<55:48>(v7465)
  t713 = extract<47:40>(v7465)
  t714 = extract<39:32>(v7465)
  t715 = extract<31:24>(v7464)
  t716 = extract<23:16>(v7464)
  t717 = extract<15:8>(v7464)
  t718 = extract<63:56>(v7478)
  t719 = extract<55:48>(v7478)
  t720 = extract<47:40>(v7478)
  t721 = extract<39:32>(v7478)
  t722 = extract<31:24>(v7478)
  t723 = extract<23:16>(v7478)
  t724 = extract<15:8>(v7478)
  t725 = extract<63:56>(v7624)
  t726 = extract<55:48>(v7624)
  t727 = extract<47:40>(v7624)
  t728 = extract<39:32>(v7624)
  t729 = extract<31:24>(v7624)
  t730 = extract<23:16>(v7624)
  t731 = extract<15:8>(v7624)
  t732 = extract<63:56>(v7650)
  t733 = extract<55:48>(v7650)
  t734 = extract<47:40>(v7650)
  t735 = extract<39:32>(v7650)
  t736 = extract<63:56>(v7641)
  t737 = extract<55:48>(v7641)
  t738 = extract<47:40>(v7641)
  t739 = extract<39:32>(v7641)
  t740 = extract<31:24>(v7641)
  t741 = extract<23:16>(v7641)
  t742 = extract<15:8>(v7641)
  t743 = extract<63:56>(v7954)
  t744 = extract<55:48>(v7954)
  t745 = extract<47:40>(v7954)
  t746 = extract<39:32>(v7954)
  t747 = extract<31:24>(v7954)
  t748 = extract<23:16>(v7954)
  t749 = extract<15:8>(v7954)
  t750 = extract<63:56>(v8037)
  t751 = extract<55:48>(v8037)
  t752 = extract<47:40>(v8037)
  t753 = extract<39:32>(v8037)
  t754 = extract<31:24>(v8037)
  t755 = extract<23:16>(v8037)
  t756 = extract<15:8>(v8037)
  t757 = extract<63:56>(v8146)
  t758 = extract<55:48>(v8146)
  t759 = extract<47:40>(v8146)
  t760 = extract<39:32>(v8146)
  t761 = extract<31:24>(v8146)
  t762 = extract<23:16>(v8146)
  t763 = extract<15:8>(v8146)
  t764 = extract<63:56>(v8195)
  t765 = extract<55:48>(v8195)
  t766 = extract<47:40>(v8195)
  t767 = extract<39:32>(v8195)
  t768 = extract<31:24>(v8195)
  t769 = extract<23:16>(v8195)
  t770 = extract<15:8>(v8195)
  t771 = concat(v8155, v8156, v8157, v8158, v8159, v8160, v8161, v8162, v2655, v2656, v2657, v2658, v2659, v2660, v2661, v2662)
  t772 = concat(v2644, v2645, v2646, v2647, v2648, v2649, v2650, v2651, v2625, v2626, v2627, v2628, v2629, v2630, v2631, v2632)
  t773 = concat(v2595, v2596, v2597, v2598, v2599, v2600, v2601, v2602, v2584, v2585, v2586, v2587, v2588, v2589, v2590, v2591)
  t774 = concat(v2535, v2536, v2537, v2538, v2539, v2540, v2541, v2542, v2524, v2525, v2526, v2527, v2528, v2529, v2530, v2531)
  t775 = concat(v2494, v2495, v2496, v2497, v2498, v2499, v2500, v2501, v2483, v2484, v2485, v2486, v2487, v2488, v2489, v2490)
  t776 = concat(v2472, v2473, v2474, v2475, v2476, v2477, v2478, v2479, v8110, v8111, v8112, v8113, v8114, v8115, v8116, v8117)
  t777 = concat(v2450, v2451, v2452, v2453, v2454, v2455, v2456, v2457, v2431, v2432, v2433, v2434, v2435, v2436, v2437, v2438)
  t778 = concat(v8059, v8060, v8061, v8062, v8063, v8064, v8065, v8066, v2285, v2286, v2287, v2288, v2289, v2290, v2291, v2292)
  t779 = concat(v2233, v2234, v2235, v2236, v2237, v2238, v2239, v2240, v2214, v2215, v2216, v2217, v2218, v2219, v2220, v2221)
  t780 = concat(v2184, v2185, v2186, v2187, v2188, v2189, v2190, v2191, v2165, v2166, v2167, v2168, v2169, v2170, v2171, v2172)
  t781 = concat(v2143, v2144, v2145, v2146, v2147, v2148, v2149, v2150, v2124, v2125, v2126, v2127, v2128, v2129, v2130, v2131)
  t782 = concat(v2075, v2076, v2077, v2078, v2079, v2080, v2081, v2082, v8048, v8049, v8050, v8051, v8052, v8053, v8054, v8055)
  t783 = extract<63:56>(v9168)
  t784 = extract<55:48>(v9168)
  t785 = extract<47:40>(v9168)
  t786 = extract<39:32>(v9168)
  t787 = extract<31:24>(v9168)
  t788 = extract<23:16>(v9168)
  t789 = extract<15:8>(v9168)
  t790 = extract<63:56>(v9189)
  t791 = extract<55:48>(v9189)
  t792 = extract<47:40>(v9189)
  t793 = extract<39:32>(v9189)
  t794 = extract<31:24>(v9189)
  t795 = extract<23:16>(v9189)
  t796 = extract<15:8>(v9189)
  t797 = extract<63:56>(v8322)
  t798 = extract<55:48>(v8322)
  t799 = extract<47:40>(v8322)
  t800 = extract<39:32>(v8322)
  t801 = extract<31:24>(v8322)
  t802 = extract<23:16>(v8322)
  t803 = extract<15:8>(v8322)
  t804 = extract<63:56>(v9250)
  t805 = extract<55:48>(v9250)
  t806 = extract<47:40>(v9250)
  t807 = extract<39:32>(v9250)
  t808 = extract<31:24>(v9250)
  t809 = extract<23:16>(v9250)
  t810 = extract<15:8>(v9250)
  t811 = extract<63:56>(v9145)
  t812 = extract<55:48>(v9145)
  t813 = extract<47:40>(v9145)
  t814 = extract<39:32>(v9145)
  t815 = extract<31:24>(v9145)
  t816 = extract<23:16>(v9145)
  t817 = extract<15:8>(v9145)
  t818 = extract<31:0>(v9280)
  t819 = (v9286 & 0x3fffff)
  t820 = extract<31:0>((0x60 + v9280))
  t821 = (v9297 & 0x3fffff)
  t822 = extract<63:56>(v9280)
  t823 = extract<55:48>(v9280)
  t824 = extract<47:40>(v9280)
  t825 = extract<39:32>(v9280)
  t826 = extract<31:24>(v9280)
  t827 = extract<23:16>(v9280)
  t828 = extract<15:8>(v9280)
  t829 = extract<31:0>(v9321)
  t830 = (v9328 & 0x3fffff)
  t831 = (v9300 - v9289)
  t832 = (extract<31:0>(v9321) + zext<?>(v9341))
  t833 = (0x3fffff & v9347)
  t834 = (v9356 - v9331)
  t835 = (extract<31:0>(v9380) + zext<?>(v9389))
  t836 = extract<63:56>(v9422)
  t837 = extract<55:48>(v9422)
  t838 = extract<47:40>(v9422)
  t839 = extract<39:32>(v9422)
  t840 = extract<31:24>(v9422)
  t841 = extract<23:16>(v9422)
  t842 = extract<15:8>(v9422)
  t843 = (v9404 - v9442)
  t844 = extract<63:56>(v9527)
  t845 = extract<55:48>(v9527)
  t846 = extract<47:40>(v9527)
  t847 = extract<39:32>(v9527)
  t848 = extract<31:24>(v9527)
  t849 = extract<23:16>(v9527)
  t850 = extract<15:8>(v9527)
  t851 = extract<63:56>(v9782)
  t852 = extract<55:48>(v9782)
  t853 = extract<47:40>(v9782)
  t854 = extract<39:32>(v9782)
  t855 = extract<31:24>(v9782)
  t856 = extract<23:16>(v9782)
  t857 = extract<15:8>(v9782)
  t858 = extract<31:0>(v9404)
  t859 = (v10083 & extract<31:0>(v9459))
  t860 = extract<63:56>(v10087)
  t861 = extract<55:48>(v10087)
  t862 = extract<47:40>(v10087)
  t863 = extract<39:32>(v10087)
  t864 = extract<31:24>(v10086)
  t865 = extract<23:16>(v10086)
  t866 = extract<15:8>(v10086)
  t867 = (v9404 - v10349)
  t868 = extract<63:56>(v10562)
  t869 = extract<55:48>(v10562)
  t870 = extract<47:40>(v10562)
  t871 = extract<39:32>(v10562)
  t872 = extract<31:24>(v10562)
  t873 = extract<23:16>(v10562)
  t874 = extract<15:8>(v10562)
  t875 = (extract<7:0>(v9404) & (((~(v10353) & ~(v10357)) == 1) ? 0x1 : 0x0))
  t876 = zext<?>(v10591)
  t877 = extract<63:56>(v10593)
  t878 = extract<55:48>(v10593)
  t879 = extract<47:40>(v10593)
  t880 = extract<39:32>(v10593)
  t881 = extract<31:24>(v10592)
  t882 = extract<23:16>(v10592)
  t883 = extract<15:8>(v10592)
  t884 = (v10677 - v10684)
  t885 = (((v10615 == 1) ? 0x1 : 0x0) & (((~(v10353) & ~(v10357)) == 1) ? 0x1 : 0x0))
  t886 = zext<?>(v10698)
  t887 = (extract<31:0>(v10696) & v10699)
  t888 = extract<63:56>(v10703)
  t889 = extract<55:48>(v10703)
  t890 = extract<47:40>(v10703)
  t891 = extract<39:32>(v10703)
  t892 = extract<31:24>(v10702)
  t893 = extract<23:16>(v10702)
  t894 = extract<15:8>(v10702)
  t895 = extract<63:56>(v10779)
  t896 = extract<55:48>(v10779)
  t897 = extract<47:40>(v10779)
  t898 = extract<39:32>(v10779)
  t899 = extract<31:24>(v10779)
  t900 = extract<23:16>(v10779)
  t901 = extract<15:8>(v10779)
  t902 = extract<63:56>(v10606)
  t903 = extract<55:48>(v10606)
  t904 = extract<47:40>(v10606)
  t905 = extract<39:32>(v10606)
  t906 = extract<31:24>(v10606)
  t907 = extract<23:16>(v10606)
  t908 = extract<15:8>(v10606)
  t909 = extract<63:56>(v10845)
  t910 = extract<55:48>(v10845)
  t911 = extract<47:40>(v10845)
  t912 = extract<39:32>(v10845)
  t913 = extract<31:24>(v10845)
  t914 = extract<23:16>(v10845)
  t915 = extract<15:8>(v10845)
  t916 = (v9404 - v10860)
  t917 = extract<63:56>(v9404)
  t918 = extract<55:48>(v9404)
  t919 = extract<47:40>(v9404)
  t920 = extract<39:32>(v9404)
  t921 = extract<31:24>(v9404)
  t922 = extract<23:16>(v9404)
  t923 = extract<15:8>(v9404)
  t924 = extract<63:56>(v10944)
  t925 = extract<55:48>(v10944)
  t926 = extract<47:40>(v10944)
  t927 = extract<39:32>(v10944)
  t928 = extract<31:24>(v10944)
  t929 = extract<23:16>(v10944)
  t930 = extract<15:8>(v10944)
  t931 = extract<63:56>(v10961)
  t932 = extract<55:48>(v10961)
  t933 = extract<47:40>(v10961)
  t934 = extract<39:32>(v10961)
  t935 = extract<31:24>(v10961)
  t936 = extract<23:16>(v10961)
  t937 = extract<15:8>(v10961)
  t938 = extract<31:0>(v10870)
  t939 = (extract<7:0>(v10870) & (((~(v10864) & ~(v10868)) == 1) ? 0x1 : 0x0))
  t940 = zext<?>(v11151)
  t941 = extract<63:56>(v11153)
  t942 = extract<55:48>(v11153)
  t943 = extract<47:40>(v11153)
  t944 = extract<39:32>(v11153)
  t945 = extract<31:24>(v11152)
  t946 = extract<23:16>(v11152)
  t947 = extract<15:8>(v11152)
  t948 = extract<63:56>(v11166)
  t949 = extract<55:48>(v11166)
  t950 = extract<47:40>(v11166)
  t951 = extract<39:32>(v11166)
  t952 = extract<31:24>(v11166)
  t953 = extract<23:16>(v11166)
  t954 = extract<15:8>(v11166)
  t955 = extract<63:56>(v11312)
  t956 = extract<55:48>(v11312)
  t957 = extract<47:40>(v11312)
  t958 = extract<39:32>(v11312)
  t959 = extract<31:24>(v11312)
  t960 = extract<23:16>(v11312)
  t961 = extract<15:8>(v11312)
  t962 = extract<63:56>(v11338)
  t963 = extract<55:48>(v11338)
  t964 = extract<47:40>(v11338)
  t965 = extract<39:32>(v11338)
  t966 = extract<63:56>(v11329)
  t967 = extract<55:48>(v11329)
  t968 = extract<47:40>(v11329)
  t969 = extract<39:32>(v11329)
  t970 = extract<31:24>(v11329)
  t971 = extract<23:16>(v11329)
  t972 = extract<15:8>(v11329)
  t973 = extract<63:56>(v11642)
  t974 = extract<55:48>(v11642)
  t975 = extract<47:40>(v11642)
  t976 = extract<39:32>(v11642)
  t977 = extract<31:24>(v11642)
  t978 = extract<23:16>(v11642)
  t979 = extract<15:8>(v11642)
  t980 = extract<63:56>(v11725)
  t981 = extract<55:48>(v11725)
  t982 = extract<47:40>(v11725)
  t983 = extract<39:32>(v11725)
  t984 = extract<31:24>(v11725)
  t985 = extract<23:16>(v11725)
  t986 = extract<15:8>(v11725)
  t987 = extract<63:56>(v11834)
  t988 = extract<55:48>(v11834)
  t989 = extract<47:40>(v11834)
  t990 = extract<39:32>(v11834)
  t991 = extract<31:24>(v11834)
  t992 = extract<23:16>(v11834)
  t993 = extract<15:8>(v11834)
  t994 = extract<63:56>(v11883)
  t995 = extract<55:48>(v11883)
  t996 = extract<47:40>(v11883)
  t997 = extract<39:32>(v11883)
  t998 = extract<31:24>(v11883)
  t999 = extract<23:16>(v11883)
  t1000 = extract<15:8>(v11883)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1423f2add: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1421c9bcd: mov rbp, rsp
    rbp = v2770;

    // 0x1421c9bd7: mov rax, qword ptr [r12 + 0xa8]
    rax = v2315;

    // 0x1421c9be6: mov r13, qword ptr [r12 + 0xf0]
    r13 = v2406;

    // 0x1421c9c14: mov rsi, r15
    rsi = v2822;

    // 0x1421c9c34: mov rdx, r15
    rdx = v2822;

    // 0x1421c9c40: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1421c9c5c: mov rbx, rcx
    rbx = v2955;

    // 0x1421c9c9d: mov r8, rcx
    r8 = v3012;

    // 0x1421c9ca0: mov r9, rcx
    r9 = v3012;

    // 0x1421c9ca3: xor r8, rdi
    r8 = v3016;

    // 0x1421c9caa: mov rcx, r8
    rcx = v3029;

    // 0x1421c9cb1: mov rdx, r8
    rdx = v3029;

    // 0x1421c9cdd: mov rdi, r9
    rdi = v3020;

    // 0x1421c9ce0: mov r10, r9
    r10 = v3020;

    // 0x1421c9ce3: xor rdi, rsi
    rdi = v3090;

    // 0x1421c9cea: mov rcx, rdi
    rcx = v3103;

    // 0x1421c9cf1: mov r8, rdi
    r8 = v3103;

    // 0x1421c9d1c: xor r9, r8
    r9 = v3160;

    // 0x1421c9d23: mov rcx, r9
    rcx = v3169;

    // 0x1421c9d2a: mov rdi, r9
    rdi = v3169;

    // 0x1421c9d48: mov r9, r10
    r9 = v3094;

    // 0x1421c9d4b: mov r11, r10
    r11 = v3094;

    // 0x1421c9d55: xor r9, r8
    r9 = v3216;

    // 0x1421c9d5c: mov rcx, r9
    rcx = v3240;

    // 0x1421c9d63: mov r10, r9
    r10 = v3240;

    // 0x1421c9d9b: imul rdi, rax
    rdi = v3307;

    // 0x1421c9db6: mov r10, r11
    r10 = v3220;

    // 0x1421c9db9: xor r10, r9
    r10 = v3346;

    // 0x1421c9dc0: mov rcx, r10
    rcx = v3357;

    // 0x1421c9dc7: mov r11, r10
    r11 = v3357;

    // 0x1421c9df6: mov r11, rcx
    r11 = v3425;

    // 0x1421c9e03: mov rdi, r13
    rdi = v2805;

    // 0x1421c9e06: xor rdi, rdx
    rdi = v3431;

    // 0x1421c9e0d: mov rcx, rdi
    rcx = v3442;

    // 0x1421c9e14: mov rsi, rdi
    rsi = v3442;

    // 0x1421c9e2b: mov r10, r13
    r10 = v2805;

    // 0x1421c9e2e: xor r10, r9
    r10 = v3478;

    // 0x1421c9e35: mov rcx, r10
    rcx = v3489;

    // 0x1421c9e3c: mov rdi, r10
    rdi = v3489;

    // 0x1421c9e43: shr rdi, cl
    rdi = v3504;

    // 0x1421c9e5e: mov r9, r13
    r9 = v2805;

    // 0x1421c9e61: xor r9, rdx
    r9 = v3540;

    // 0x1421c9e68: mov rcx, r9
    rcx = v3551;

    // 0x1421c9e6f: mov r10, r9
    r10 = v3551;

    // 0x1421c9eb0: sub r9, r11
    r9 = v3636;

    // 0x1421c9eb3: mov r8, r11
    r8 = v3429;

    // 0x1421c9ec1: imul r9, rdi
    r9 = v3659;

    // 0x1421c9ed5: mov r10, r13
    r10 = v2805;

    // 0x1421c9edc: xor r10, rdi
    r10 = v3680;

    // 0x1421c9ee3: mov rcx, r10
    rcx = v3702;

    // 0x1421c9eea: mov r11, r10
    r11 = v3702;

    // 0x1421c9f1a: mov r10, rcx
    r10 = v3772;

    // 0x1421c9f2b: mov rdx, r13
    rdx = v2805;

    // 0x1421c9f2e: xor rdx, rax
    rdx = v3792;

    // 0x1421c9f35: mov rcx, rdx
    rcx = v3803;

    // 0x1421c9f3c: mov rdi, rdx
    rdi = v3803;

    // 0x1421c9f50: add r8, r9
    r8 = v3667;

    // 0x1421c9f77: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2673;

    // 0x1421c9f7b: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v2051;

    // 0x1421c9f8c: mov r10, rsi
    r10 = v3894;

    // 0x1421c9f8f: xor r10, rdx
    r10 = t1;

    // 0x1421c9f92: imul r10, rdx
    r10 = t2;

    // 0x1421c9f96: mov rcx, r10
    rcx = v3907;

    // 0x1421c9f99: shr rcx, 0x3c
    rcx = t3;

    // 0x1421c9f9d: mov rdi, r10
    rdi = v3907;

    // 0x1421c9fa0: shr rdi, 0x20
    rdi = t4;

    // 0x1421c9fa4: shr rdi, cl
    rdi = t5;

    // 0x1421c9fa7: xor rdi, r10
    rdi = t6;

    // 0x1421c9faa: imul rdi, rdx
    rdi = t7;

    // 0x1421c9fb8: mov r11, rsi
    r11 = v3894;

    // 0x1421c9fbb: xor r11, r10
    r11 = t8;

    // 0x1421c9fbe: imul r11, r10
    r11 = t9;

    // 0x1421c9fc2: mov rcx, r11
    rcx = v3958;

    // 0x1421c9fc5: shr rcx, 0x3c
    rcx = t10;

    // 0x1421c9fc9: mov rdx, r11
    rdx = v3958;

    // 0x1421c9fcc: shr rdx, 0x20
    rdx = t11;

    // 0x1421c9fd0: shr rdx, cl
    rdx = t12;

    // 0x1421c9fd3: xor rdx, r11
    rdx = t13;

    // 0x1421c9fd6: imul rdx, r10
    rdx = t14;

    // 0x1421c9fda: xor rdx, rdi
    rdx = t15;

    // 0x1421c9fe7: mov r11, rsi
    r11 = v3894;

    // 0x1421c9fea: xor r11, r10
    r11 = t16;

    // 0x1421c9fed: imul r11, r10
    r11 = t17;

    // 0x1421c9ff1: mov rcx, r11
    rcx = v4016;

    // 0x1421c9ff4: shr rcx, 0x3c
    rcx = t18;

    // 0x1421c9ff8: mov rbx, r11
    rbx = v4016;

    // 0x1421c9ffb: shr rbx, 0x20
    rbx = t19;

    // 0x1421c9fff: shr rbx, cl
    rbx = t20;

    // 0x1421ca00c: xor rcx, rdx
    rcx = t21;

    // 0x1421ca00f: xor rbx, r11
    rbx = t22;

    // 0x1421ca012: imul rbx, r10
    rbx = t23;

    // 0x1421ca016: xor rbx, rdi
    rbx = t24;

    // 0x1421ca023: xor rdx, rbx
    rdx = t25;

    // 0x1421ca02b: mov r10, r8
    r10 = v3850;

    // 0x1421ca02e: add r10, r12
    r10 = v4090;

    // 0x1421ca04a: imul r8, r10
    r8 = v4113;

    // 0x1421ca04e: or rdx, rcx
    rdx = t26;

    // 0x1421ca051: sete dl
    rdx = t27;

    // 0x1421ca05e: mov r11, rsi
    r11 = v3894;

    // 0x1421ca061: xor r11, r10
    r11 = t28;

    // 0x1421ca064: imul r11, r10
    r11 = t29;

    // 0x1421ca068: mov rcx, r11
    rcx = v4158;

    // 0x1421ca06b: shr rcx, 0x3c
    rcx = t30;

    // 0x1421ca06f: mov rbx, r11
    rbx = v4158;

    // 0x1421ca072: shr rbx, 0x20
    rbx = t31;

    // 0x1421ca076: shr rbx, cl
    rbx = t32;

    // 0x1421ca079: xor rbx, r11
    rbx = t33;

    // 0x1421ca07c: imul rbx, r10
    rbx = t34;

    // 0x1421ca080: and dl, al
    rdx = t35;

    // 0x1421ca082: xor rbx, rdi
    rbx = t36;

    // 0x1421ca097: sete cl
    rcx = t37;

    // 0x1421ca09a: movzx eax, dl
    rax = t38;

    // 0x1421ca09d: and ecx, eax
    rcx = t39;

    // 0x1421ca09f: mov r10, rcx
    r10 = v4231;

    // 0x1421ca0b0: xor rsi, rax
    rsi = t40;

    // 0x1421ca0b3: imul rsi, rax
    rsi = t41;

    // 0x1421ca0b7: mov rcx, rsi
    rcx = v4260;

    // 0x1421ca0ba: shr rcx, 0x3c
    rcx = t42;

    // 0x1421ca0be: mov rdx, rsi
    rdx = v4260;

    // 0x1421ca0c1: shr rdx, 0x20
    rdx = t43;

    // 0x1421ca0c5: shr rdx, cl
    rdx = t44;

    // 0x1421ca0c8: xor rdx, rsi
    rdx = t45;

    // 0x1421ca0cb: imul rdx, rax
    rdx = t46;

    // 0x1421ca0cf: xor rdx, rdi
    rdx = t47;

    // 0x1421ca0d2: add r12, r9
    r12 = v3667;

    // 0x1421ca0d9: sub rdx, qword ptr [rbp - 0x48]
    rdx = v4300;

    // 0x1421ca0dd: mov rax, rdx
    rax = v4326;

    // 0x1421ca0e0: sub rax, r12
    rax = t48;

    // 0x1421ca0e7: sub rax, r8
    rax = t49;

    // 0x1421ca0f4: add rsi, rax
    rsi = t50;

    // 0x1421ca0f7: imul rsi, r10
    rsi = t51;

    // 0x1421ca10c: mov rax, r15
    rax = v2937;

    // 0x1421ca121: mov r15, qword ptr [rbp - 0x60]
    r15 = v2805;

    // 0x1421ca125: mov rdi, r15
    rdi = v4415;

    // 0x1421ca128: xor rdi, r9
    rdi = v4413;

    // 0x1421ca12f: mov rcx, rdi
    rcx = v4426;

    // 0x1421ca136: mov r11, rdi
    r11 = v4426;

    // 0x1421ca140: mov rcx, qword ptr [rbp - 0x30]
    rcx = v2673;

    // 0x1421ca144: mov r14, qword ptr [rcx]
    r14 = v2710;

    // 0x1421ca147: mov rcx, qword ptr [rcx + 0xc0]
    rcx = v2390;

    // 0x1421ca155: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3060;

    // 0x1421ca159: mov r10, qword ptr [rbp - 0x18]
    r10 = v2955;

    // 0x1421ca15d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v3315;

    // 0x1421ca165: lea rcx, [r8 + rsi]
    rcx = t52;

    // 0x1421ca16d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v4092;

    // 0x1421ca171: add rcx, rsi
    rcx = t53;

    // 0x1421ca17e: sub rsi, rcx
    rsi = t54;

    // 0x1421ca181: mov r12, rsi
    r12 = v4514;

    // 0x1421ca195: mov r8, r15
    r8 = v4415;

    // 0x1421ca198: xor r8, rdi
    r8 = v4535;

    // 0x1421ca19f: mov rcx, r8
    rcx = v4546;

    // 0x1421ca1a6: mov rsi, r8
    rsi = v4546;

    // 0x1421ca1c4: mov r8, r15
    r8 = v4415;

    // 0x1421ca1c7: xor r8, rdi
    r8 = v4593;

    // 0x1421ca1ce: mov rcx, r8
    rcx = v4604;

    // 0x1421ca1d5: mov r10, r8
    r10 = v4604;

    // 0x1421ca20f: imul r12, rdi
    r12 = v4522;

    // 0x1421ca21a: sete r12b
    r12 = t55;

    // 0x1421ca228: mov rdi, r15
    rdi = v4415;

    // 0x1421ca22b: xor rdi, rsi
    rdi = v4715;

    // 0x1421ca232: mov rcx, rdi
    rcx = v4726;

    // 0x1421ca239: mov r8, rdi
    r8 = v4726;

    // 0x1421ca24a: and r12b, r13b
    r12 = t55;

    // 0x1421ca268: mov r10, qword ptr [rbp - 0x48]
    r10 = v3429;

    // 0x1421ca26c: sub r13, r10
    r13 = v4799;

    // 0x1421ca26f: mov rcx, qword ptr [rbp - 8]
    rcx = v4121;

    // 0x1421ca273: imul r13, rcx
    r13 = v4803;

    // 0x1421ca277: sub rdx, r13
    rdx = t56;

    // 0x1421ca284: add rax, rdx
    rax = t57;

    // 0x1421ca287: mov rdx, qword ptr [rbp - 0x68]
    rdx = v4231;

    // 0x1421ca28b: imul rax, rdx
    rax = t58;

    // 0x1421ca293: mov rax, rdx
    rax = v4835;

    // 0x1421ca296: or rax, rcx
    rax = t59;

    // 0x1421ca299: mov rcx, qword ptr [rbp - 0x38]
    rcx = v3618;

    // 0x1421ca29d: or rcx, qword ptr [rbp - 0x20]
    rcx = v4861;

    // 0x1421ca2a5: mov rdx, rax
    rdx = v4854;

    // 0x1421ca2ac: or rdx, rcx
    rdx = t60;

    // 0x1421ca2af: mov r9, rdx
    r9 = v4894;

    // 0x1421ca2d2: xor r15, rdi
    r15 = v4924;

    // 0x1421ca2d9: mov rcx, r15
    rcx = v4933;

    // 0x1421ca2e0: mov rsi, r15
    rsi = v4933;

    // 0x1421ca304: mov r15, qword ptr [rbp - 0x58]
    r15 = v2937;

    // 0x1421ca328: add r10, r14
    r10 = v4457;

    // 0x1421ca32b: imul r8, rax
    r8 = t61;

    // 0x1421ca332: sub r14, r8
    r14 = t62;

    // 0x1421ca33f: add rdi, r14
    rdi = t63;

    // 0x1421ca342: add r14, rsi
    r14 = t64;

    // 0x1421ca34d: sub rsi, qword ptr [rbp - 0x78]
    rsi = t65;

    // 0x1421ca351: mov r11, qword ptr [rbp - 0x10]
    r11 = v4691;

    // 0x1421ca355: sub rsi, r11
    rsi = t66;

    // 0x1421ca362: add rax, rsi
    rax = t67;

    // 0x1421ca365: mov rcx, qword ptr [rbp - 0x80]
    rcx = v4307;

    // 0x1421ca36c: add rcx, qword ptr [rbp - 0x28]
    rcx = t68;

    // 0x1421ca370: add rcx, r11
    rcx = t69;

    // 0x1421ca373: mov r15, rbx
    r15 = v4964;

    // 0x1421ca384: add rcx, rsi
    rcx = t70;

    // 0x1421ca387: add rcx, rax
    rcx = v5151;

    // 0x1421ca38a: mov rbx, rcx
    rbx = v5159;

    // 0x1421ca38d: mov r11, qword ptr [rbp - 0xa0]
    r11 = v2792;

    // 0x1421ca394: imul r9, r11
    r9 = t71;

    // 0x1421ca3a2: imul rax, r9
    rax = t72;

    // 0x1421ca3a6: add rax, qword ptr [rbp - 0x98]
    rax = t73;

    // 0x1421ca3ad: mov rcx, qword ptr [rbp - 0x18]
    rcx = v4678;

    // 0x1421ca3b1: imul rdi, rcx
    rdi = v5057;

    // 0x1421ca3b5: sub r14, rdi
    r14 = t74;

    // 0x1421ca3c2: add rsi, r14
    rsi = t75;

    // 0x1421ca3c9: mov r14, r15
    r14 = v5143;

    // 0x1421ca3cc: or r14, rcx
    r14 = v5189;

    // 0x1421ca3e7: imul r9, r15
    r9 = t76;

    // 0x1421ca3eb: add r9, rcx
    r9 = t77;

    // 0x1421ca3ee: imul r9, r14
    r9 = v5238;

    // 0x1421ca3f2: add r9, rax
    r9 = t78;

    // 0x1421ca3f5: mov r11, qword ptr [rbp - 0x30]
    r11 = v2673;

    // 0x1421ca411: add rax, qword ptr [rbp - 0x90]
    rax = v3094;

    // 0x1421ca426: add rdx, qword ptr [rbp - 0x20]
    rdx = v4909;

    // 0x1421ca42e: add rdx, rax
    rdx = v5288;

    // 0x1421ca438: add r8, r12
    r8 = t79;

    // 0x1421ca43b: add r8, rdi
    r8 = t80;

    // 0x1421ca448: add rax, r8
    rax = t81;

    // 0x1421ca44b: add rax, rsi
    rax = v5351;

    // 0x1421ca455: mov r12, r11
    r12 = v5258;

    // 0x1421ca458: mov rsi, qword ptr [rbp - 0x88]
    rsi = v4459;

    // 0x1421ca472: add rax, qword ptr [rbp - 0x50]
    rax = t82;

    // 0x1421ca487: mov rdx, qword ptr [rbp - 0x38]
    rdx = v4863;

    // 0x1421ca48b: imul rax, rdx
    rax = v5427;

    // 0x1421ca499: imul rdx, rcx
    rdx = v5435;

    // 0x1421ca4aa: imul rcx, qword ptr [rbp - 8]
    rcx = t83;

    // 0x1421ca4af: sub rdx, rcx
    rdx = t84;

    // 0x1421ca4bc: add rdx, rdi
    rdx = t85;

    // 0x1421ca4bf: add rdx, 0xcb920
    rdx = t86;

    // 0x1421ca4c6: imul rdx, r14
    rdx = v5473;

    // 0x1421ca4cd: add rax, rcx
    rax = t87;

    // 0x1421ca4d0: add rax, rdx
    rax = t88;

    // 0x1421ca4dd: add rcx, rax
    rcx = t89;

    // 0x1421ca4e0: add rcx, rbx
    rcx = t90;

    // 0x1421ca4ea: pop rbp
    rbp = v2057;

    // 0x1421c9bcd: mov rbp, rsp
    rbp = v5540;

    // 0x1421c9bd7: mov rax, qword ptr [r12 + 0xa8]
    rax = v5250;

    // 0x1421c9be6: mov r13, qword ptr [r12 + 0xf0]
    r13 = v5314;

    // 0x1421c9c00: imul r15, rax
    r15 = t91;

    // 0x1421c9c09: mov edx, r15d
    rdx = t92;

    // 0x1421c9c0c: and edx, ecx
    rdx = t93;

    // 0x1421c9c0e: lea eax, [r15 + 0x60]
    rax = t94;

    // 0x1421c9c12: and eax, ecx
    rax = t95;

    // 0x1421c9c14: mov rsi, r15
    rsi = v5592;

    // 0x1421c9c1e: shr rsi, 0x16
    rsi = t96;

    // 0x1421c9c22: mov edi, esi
    rdi = t97;

    // 0x1421c9c24: and edi, ecx
    rdi = t98;

    // 0x1421c9c28: adc esi, 0
    rsi = t99;

    // 0x1421c9c2b: and ecx, esi
    rcx = t100;

    // 0x1421c9c2d: shl rsi, 0x16
    rsi = t101;

    // 0x1421c9c31: or rax, rsi
    rax = t102;

    // 0x1421c9c34: mov rdx, r15
    rdx = v5592;

    // 0x1421c9c37: shr rdx, 0x2c
    rdx = t103;

    // 0x1421c9c3d: adc edx, 0
    rdx = t104;

    // 0x1421c9c40: mov r15, qword ptr [r12 + 0x198]
    r15 = v5359;

    // 0x1421c9c48: shl rdx, 0x2c
    rdx = t105;

    // 0x1421c9c56: and rcx, rax
    rcx = t106;

    // 0x1421c9c59: or rcx, rdx
    rcx = t107;

    // 0x1421c9c5c: mov rbx, rcx
    rbx = v5734;

    // 0x1421c9c72: seta al
    rax = t108;

    // 0x1421c9c7f: xor rsi, r15
    rsi = t109;

    // 0x1421c9c9d: mov r8, rcx
    r8 = v5791;

    // 0x1421c9ca0: mov r9, rcx
    r9 = v5791;

    // 0x1421c9ca3: xor r8, rdi
    r8 = v5795;

    // 0x1421c9caa: mov rcx, r8
    rcx = v5808;

    // 0x1421c9cb1: mov rdx, r8
    rdx = v5808;

    // 0x1421c9cc5: add rcx, rsi
    rcx = t110;

    // 0x1421c9cdd: mov rdi, r9
    rdi = v5799;

    // 0x1421c9ce0: mov r10, r9
    r10 = v5799;

    // 0x1421c9ce3: xor rdi, rsi
    rdi = v5869;

    // 0x1421c9cea: mov rcx, rdi
    rcx = v5882;

    // 0x1421c9cf1: mov r8, rdi
    r8 = v5882;

    // 0x1421c9d1c: xor r9, r8
    r9 = v5939;

    // 0x1421c9d23: mov rcx, r9
    rcx = v5948;

    // 0x1421c9d2a: mov rdi, r9
    rdi = v5948;

    // 0x1421c9d48: mov r9, r10
    r9 = v5873;

    // 0x1421c9d4b: mov r11, r10
    r11 = v5873;

    // 0x1421c9d55: xor r9, r8
    r9 = v5995;

    // 0x1421c9d5c: mov rcx, r9
    rcx = v6019;

    // 0x1421c9d63: mov r10, r9
    r10 = v6019;

    // 0x1421c9d98: sub rdi, rbx
    rdi = t111;

    // 0x1421c9d9b: imul rdi, rax
    rdi = t112;

    // 0x1421c9db6: mov r10, r11
    r10 = v5999;

    // 0x1421c9db9: xor r10, r9
    r10 = v6125;

    // 0x1421c9dc0: mov rcx, r10
    rcx = v6136;

    // 0x1421c9dc7: mov r11, r10
    r11 = v6136;

    // 0x1421c9df6: mov r11, rcx
    r11 = v6204;

    // 0x1421c9e03: mov rdi, r13
    rdi = v5575;

    // 0x1421c9e06: xor rdi, rdx
    rdi = v6210;

    // 0x1421c9e0d: mov rcx, rdi
    rcx = v6221;

    // 0x1421c9e14: mov rsi, rdi
    rsi = v6221;

    // 0x1421c9e2b: mov r10, r13
    r10 = v5575;

    // 0x1421c9e2e: xor r10, r9
    r10 = v6257;

    // 0x1421c9e35: mov rcx, r10
    rcx = v6268;

    // 0x1421c9e3c: mov rdi, r10
    rdi = v6268;

    // 0x1421c9e43: shr rdi, cl
    rdi = v6283;

    // 0x1421c9e5e: mov r9, r13
    r9 = v5575;

    // 0x1421c9e61: xor r9, rdx
    r9 = v6319;

    // 0x1421c9e68: mov rcx, r9
    rcx = v6330;

    // 0x1421c9e6f: mov r10, r9
    r10 = v6330;

    // 0x1421c9e9d: mov edi, r15d
    rdi = t113;

    // 0x1421c9ea0: and edi, eax
    rdi = t114;

    // 0x1421c9eb0: sub r9, r11
    r9 = v6417;

    // 0x1421c9eb3: mov r8, r11
    r8 = v6208;

    // 0x1421c9ec1: imul r9, rdi
    r9 = t115;

    // 0x1421c9ed5: mov r10, r13
    r10 = v5575;

    // 0x1421c9edc: xor r10, rdi
    r10 = v6461;

    // 0x1421c9ee3: mov rcx, r10
    rcx = v6483;

    // 0x1421c9eea: mov r11, r10
    r11 = v6483;

    // 0x1421c9f1a: mov r10, rcx
    r10 = v6553;

    // 0x1421c9f2b: mov rdx, r13
    rdx = v5575;

    // 0x1421c9f2e: xor rdx, rax
    rdx = v6573;

    // 0x1421c9f35: mov rcx, rdx
    rcx = v6584;

    // 0x1421c9f3c: mov rdi, rdx
    rdi = v6584;

    // 0x1421c9f50: add r8, r9
    r8 = v6448;

    // 0x1421c9f53: sub rdi, r8
    rdi = t116;

    // 0x1421c9f60: add r12, rdi
    r12 = t117;

    // 0x1421c9f74: seta al
    rax = t118;

    // 0x1421c9f77: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5378;

    // 0x1421c9f7b: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v2051;

    // 0x1421c9f8c: mov r10, rsi
    r10 = v6675;

    // 0x1421c9f8f: xor r10, rdx
    r10 = t119;

    // 0x1421c9f92: imul r10, rdx
    r10 = t120;

    // 0x1421c9f96: mov rcx, r10
    rcx = v6688;

    // 0x1421c9f99: shr rcx, 0x3c
    rcx = t121;

    // 0x1421c9f9d: mov rdi, r10
    rdi = v6688;

    // 0x1421c9fa0: shr rdi, 0x20
    rdi = t122;

    // 0x1421c9fa4: shr rdi, cl
    rdi = t123;

    // 0x1421c9fa7: xor rdi, r10
    rdi = t124;

    // 0x1421c9faa: imul rdi, rdx
    rdi = t125;

    // 0x1421c9fb8: mov r11, rsi
    r11 = v6675;

    // 0x1421c9fbb: xor r11, r10
    r11 = t126;

    // 0x1421c9fbe: imul r11, r10
    r11 = t127;

    // 0x1421c9fc2: mov rcx, r11
    rcx = v6739;

    // 0x1421c9fc5: shr rcx, 0x3c
    rcx = t128;

    // 0x1421c9fc9: mov rdx, r11
    rdx = v6739;

    // 0x1421c9fcc: shr rdx, 0x20
    rdx = t129;

    // 0x1421c9fd0: shr rdx, cl
    rdx = t130;

    // 0x1421c9fd3: xor rdx, r11
    rdx = t131;

    // 0x1421c9fd6: imul rdx, r10
    rdx = t132;

    // 0x1421c9fda: xor rdx, rdi
    rdx = t133;

    // 0x1421c9fe7: mov r11, rsi
    r11 = v6675;

    // 0x1421c9fea: xor r11, r10
    r11 = t134;

    // 0x1421c9fed: imul r11, r10
    r11 = t135;

    // 0x1421c9ff1: mov rcx, r11
    rcx = v6797;

    // 0x1421c9ff4: shr rcx, 0x3c
    rcx = t136;

    // 0x1421c9ff8: mov rbx, r11
    rbx = v6797;

    // 0x1421c9ffb: shr rbx, 0x20
    rbx = t137;

    // 0x1421c9fff: shr rbx, cl
    rbx = t138;

    // 0x1421ca00c: xor rcx, rdx
    rcx = t139;

    // 0x1421ca00f: xor rbx, r11
    rbx = t140;

    // 0x1421ca012: imul rbx, r10
    rbx = t141;

    // 0x1421ca016: xor rbx, rdi
    rbx = t142;

    // 0x1421ca023: xor rdx, rbx
    rdx = t143;

    // 0x1421ca026: mov ebx, r15d
    rbx = t144;

    // 0x1421ca029: and bl, al
    rbx = t145;

    // 0x1421ca02b: mov r10, r8
    r10 = v6631;

    // 0x1421ca02e: add r10, r12
    r10 = v6872;

    // 0x1421ca03f: sub r8, r10
    r8 = t146;

    // 0x1421ca042: movzx r10d, bl
    r10 = t147;

    // 0x1421ca04a: imul r8, r10
    r8 = t148;

    // 0x1421ca04e: or rdx, rcx
    rdx = t149;

    // 0x1421ca051: sete dl
    rdx = t150;

    // 0x1421ca05e: mov r11, rsi
    r11 = v6675;

    // 0x1421ca061: xor r11, r10
    r11 = t151;

    // 0x1421ca064: imul r11, r10
    r11 = t152;

    // 0x1421ca068: mov rcx, r11
    rcx = v6942;

    // 0x1421ca06b: shr rcx, 0x3c
    rcx = t153;

    // 0x1421ca06f: mov rbx, r11
    rbx = v6942;

    // 0x1421ca072: shr rbx, 0x20
    rbx = t154;

    // 0x1421ca076: shr rbx, cl
    rbx = t155;

    // 0x1421ca079: xor rbx, r11
    rbx = t156;

    // 0x1421ca07c: imul rbx, r10
    rbx = t157;

    // 0x1421ca080: and dl, al
    rdx = t158;

    // 0x1421ca082: xor rbx, rdi
    rbx = t159;

    // 0x1421ca097: sete cl
    rcx = t160;

    // 0x1421ca09a: movzx eax, dl
    rax = t161;

    // 0x1421ca09d: and ecx, eax
    rcx = t162;

    // 0x1421ca09f: mov r10, rcx
    r10 = v7015;

    // 0x1421ca0b0: xor rsi, rax
    rsi = t163;

    // 0x1421ca0b3: imul rsi, rax
    rsi = t164;

    // 0x1421ca0b7: mov rcx, rsi
    rcx = v7044;

    // 0x1421ca0ba: shr rcx, 0x3c
    rcx = t165;

    // 0x1421ca0be: mov rdx, rsi
    rdx = v7044;

    // 0x1421ca0c1: shr rdx, 0x20
    rdx = t166;

    // 0x1421ca0c5: shr rdx, cl
    rdx = t167;

    // 0x1421ca0c8: xor rdx, rsi
    rdx = t168;

    // 0x1421ca0cb: imul rdx, rax
    rdx = t169;

    // 0x1421ca0cf: xor rdx, rdi
    rdx = t170;

    // 0x1421ca0d2: add r12, r9
    r12 = v6448;

    // 0x1421ca0d9: sub rdx, qword ptr [rbp - 0x48]
    rdx = v7084;

    // 0x1421ca0dd: mov rax, rdx
    rax = v7110;

    // 0x1421ca0e0: sub rax, r12
    rax = t171;

    // 0x1421ca0e7: sub rax, r8
    rax = t172;

    // 0x1421ca0f4: add rsi, rax
    rsi = t173;

    // 0x1421ca0f7: imul rsi, r10
    rsi = t174;

    // 0x1421ca10c: mov rax, r15
    rax = v5716;

    // 0x1421ca113: seta r13b
    r13 = t175;

    // 0x1421ca121: mov r15, qword ptr [rbp - 0x60]
    r15 = v5575;

    // 0x1421ca125: mov rdi, r15
    rdi = v7199;

    // 0x1421ca128: xor rdi, r9
    rdi = v7197;

    // 0x1421ca12f: mov rcx, rdi
    rcx = v7210;

    // 0x1421ca136: mov r11, rdi
    r11 = v7210;

    // 0x1421ca140: mov rcx, qword ptr [rbp - 0x30]
    rcx = v5378;

    // 0x1421ca144: mov r14, qword ptr [rcx]
    r14 = v5167;

    // 0x1421ca147: mov rcx, qword ptr [rcx + 0xc0]
    rcx = v2390;

    // 0x1421ca155: mov rcx, qword ptr [rbp - 0x28]
    rcx = v5839;

    // 0x1421ca159: mov r10, qword ptr [rbp - 0x18]
    r10 = v5734;

    // 0x1421ca15d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6094;

    // 0x1421ca165: lea rcx, [r8 + rsi]
    rcx = t176;

    // 0x1421ca16d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v6874;

    // 0x1421ca171: add rcx, rsi
    rcx = t177;

    // 0x1421ca17e: sub rsi, rcx
    rsi = t178;

    // 0x1421ca181: mov r12, rsi
    r12 = v7298;

    // 0x1421ca195: mov r8, r15
    r8 = v7199;

    // 0x1421ca198: xor r8, rdi
    r8 = v7319;

    // 0x1421ca19f: mov rcx, r8
    rcx = v7330;

    // 0x1421ca1a6: mov rsi, r8
    rsi = v7330;

    // 0x1421ca1c4: mov r8, r15
    r8 = v7199;

    // 0x1421ca1c7: xor r8, rdi
    r8 = v7377;

    // 0x1421ca1ce: mov rcx, r8
    rcx = v7388;

    // 0x1421ca1d5: mov r10, r8
    r10 = v7388;

    // 0x1421ca203: mov ebx, eax
    rbx = t179;

    // 0x1421ca205: and bl, r13b
    rbx = t180;

    // 0x1421ca208: movzx edi, bl
    rdi = t181;

    // 0x1421ca20f: imul r12, rdi
    r12 = t182;

    // 0x1421ca21a: sete r12b
    r12 = t183;

    // 0x1421ca228: mov rdi, r15
    rdi = v7199;

    // 0x1421ca22b: xor rdi, rsi
    rdi = v7502;

    // 0x1421ca232: mov rcx, rdi
    rcx = v7513;

    // 0x1421ca239: mov r8, rdi
    r8 = v7513;

    // 0x1421ca24a: and r12b, r13b
    r12 = t183;

    // 0x1421ca268: mov r10, qword ptr [rbp - 0x48]
    r10 = v6208;

    // 0x1421ca26c: sub r13, r10
    r13 = v7586;

    // 0x1421ca26f: mov rcx, qword ptr [rbp - 8]
    rcx = v6905;

    // 0x1421ca273: imul r13, rcx
    r13 = t184;

    // 0x1421ca277: sub rdx, r13
    rdx = t185;

    // 0x1421ca284: add rax, rdx
    rax = t186;

    // 0x1421ca287: mov rdx, qword ptr [rbp - 0x68]
    rdx = v7015;

    // 0x1421ca28b: imul rax, rdx
    rax = t187;

    // 0x1421ca293: mov rax, rdx
    rax = v7622;

    // 0x1421ca296: or rax, rcx
    rax = t188;

    // 0x1421ca299: mov rcx, qword ptr [rbp - 0x38]
    rcx = v6399;

    // 0x1421ca29d: or rcx, qword ptr [rbp - 0x20]
    rcx = v7648;

    // 0x1421ca2a5: mov rdx, rax
    rdx = v7641;

    // 0x1421ca2ac: or rdx, rcx
    rdx = t189;

    // 0x1421ca2af: mov r9, rdx
    r9 = v7681;

    // 0x1421ca2d2: xor r15, rdi
    r15 = v7711;

    // 0x1421ca2d9: mov rcx, r15
    rcx = v7720;

    // 0x1421ca2e0: mov rsi, r15
    rsi = v7720;

    // 0x1421ca304: mov r15, qword ptr [rbp - 0x58]
    r15 = v5716;

    // 0x1421ca308: xor r12, r15
    r12 = t190;

    // 0x1421ca315: xor rdi, r15
    rdi = t191;

    // 0x1421ca318: sub rdi, r12
    rdi = t192;

    // 0x1421ca325: add r8, rdi
    r8 = t193;

    // 0x1421ca328: add r10, r14
    r10 = v7241;

    // 0x1421ca32b: imul r8, rax
    r8 = t194;

    // 0x1421ca32f: sub r14, r12
    r14 = t195;

    // 0x1421ca332: sub r14, r8
    r14 = t196;

    // 0x1421ca33f: add rdi, r14
    rdi = t197;

    // 0x1421ca342: add r14, rsi
    r14 = t198;

    // 0x1421ca345: sub rsi, qword ptr [rbp - 0x40]
    rsi = t199;

    // 0x1421ca349: sub rsi, qword ptr [rbp - 0x70]
    rsi = t200;

    // 0x1421ca34d: sub rsi, qword ptr [rbp - 0x78]
    rsi = t201;

    // 0x1421ca351: mov r11, qword ptr [rbp - 0x10]
    r11 = v7478;

    // 0x1421ca355: sub rsi, r11
    rsi = t202;

    // 0x1421ca362: add rax, rsi
    rax = t203;

    // 0x1421ca365: mov rcx, qword ptr [rbp - 0x80]
    rcx = v7091;

    // 0x1421ca369: add rcx, r10
    rcx = t204;

    // 0x1421ca36c: add rcx, qword ptr [rbp - 0x28]
    rcx = t205;

    // 0x1421ca370: add rcx, r11
    rcx = t206;

    // 0x1421ca373: mov r15, rbx
    r15 = v7751;

    // 0x1421ca384: add rcx, rsi
    rcx = t207;

    // 0x1421ca387: add rcx, rax
    rcx = v7938;

    // 0x1421ca38a: mov rbx, rcx
    rbx = v7946;

    // 0x1421ca38d: mov r11, qword ptr [rbp - 0xa0]
    r11 = v5562;

    // 0x1421ca394: imul r9, r11
    r9 = t208;

    // 0x1421ca3a2: imul rax, r9
    rax = t209;

    // 0x1421ca3a6: add rax, qword ptr [rbp - 0x98]
    rax = t210;

    // 0x1421ca3ad: mov rcx, qword ptr [rbp - 0x18]
    rcx = v7465;

    // 0x1421ca3b1: imul rdi, rcx
    rdi = t211;

    // 0x1421ca3b5: sub r14, rdi
    r14 = t212;

    // 0x1421ca3c2: add rsi, r14
    rsi = t213;

    // 0x1421ca3c9: mov r14, r15
    r14 = v7930;

    // 0x1421ca3cc: or r14, rcx
    r14 = v7976;

    // 0x1421ca3d9: imul rcx, r11
    rcx = t214;

    // 0x1421ca3e7: imul r9, r15
    r9 = t215;

    // 0x1421ca3eb: add r9, rcx
    r9 = t216;

    // 0x1421ca3ee: imul r9, r14
    r9 = t217;

    // 0x1421ca3f2: add r9, rax
    r9 = t218;

    // 0x1421ca3f5: mov r11, qword ptr [rbp - 0x30]
    r11 = v5378;

    // 0x1421ca411: add rax, qword ptr [rbp - 0x90]
    rax = v5873;

    // 0x1421ca426: add rdx, qword ptr [rbp - 0x20]
    rdx = v7696;

    // 0x1421ca42e: add rdx, rax
    rdx = v8075;

    // 0x1421ca438: add r8, r12
    r8 = t219;

    // 0x1421ca43b: add r8, rdi
    r8 = t220;

    // 0x1421ca448: add rax, r8
    rax = t221;

    // 0x1421ca44b: add rax, rsi
    rax = v8138;

    // 0x1421ca455: mov r12, r11
    r12 = v8045;

    // 0x1421ca458: mov rsi, qword ptr [rbp - 0x88]
    rsi = v7243;

    // 0x1421ca45f: add r10, rsi
    r10 = t222;

    // 0x1421ca462: add r10, r13
    r10 = t223;

    // 0x1421ca46f: add rax, r10
    rax = t224;

    // 0x1421ca472: add rax, qword ptr [rbp - 0x50]
    rax = t225;

    // 0x1421ca487: mov rdx, qword ptr [rbp - 0x38]
    rdx = v7650;

    // 0x1421ca48b: imul rax, rdx
    rax = t226;

    // 0x1421ca499: imul rdx, rcx
    rdx = t227;

    // 0x1421ca4a7: add rcx, rdx
    rcx = t228;

    // 0x1421ca4aa: imul rcx, qword ptr [rbp - 8]
    rcx = t229;

    // 0x1421ca4af: sub rdx, rcx
    rdx = t230;

    // 0x1421ca4bc: add rdx, rdi
    rdx = t231;

    // 0x1421ca4bf: add rdx, 0xcb920
    rdx = t232;

    // 0x1421ca4c6: imul rdx, r14
    rdx = t233;

    // 0x1421ca4ca: add rax, rsi
    rax = t234;

    // 0x1421ca4cd: add rax, rcx
    rax = t235;

    // 0x1421ca4d0: add rax, rdx
    rax = t236;

    // 0x1421ca4dd: add rcx, rax
    rcx = t237;

    // 0x1421ca4e0: add rcx, rbx
    rcx = t238;

    // 0x1421ca4ea: pop rbp
    rbp = v5535;

    // 0x14038d51d: mov rax, qword ptr [r12 + 0x198]
    rax = v8146;

    // 0x14038d525: mov rbx, qword ptr [r12 + 0x1a0]
    rbx = v8195;

    // 0x14038d534: mov rsp, r12
    rsp = v8165;

    // 0x14038d537: lea rdx, [r12 + rax]
    rdx = t239;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    zmm0 = t240;
    zmm0 = t241;
    zmm0 = t242;
    zmm0 = t243;
    zmm0 = t244;
    zmm0 = t245;
    zmm0 = t246;
    zmm0 = t247;
    zmm0 = t248;
    zmm0 = t249;
    zmm0 = t250;
    zmm0 = t251;

    // 0x14038d54f: add rsp, rax
    rsp = t252;

    // 0x14038d56b: mov r12, rsp
    r12 = v9136;

    // 0x14038d56e: and rsp, 0xfffffffffffffff0
    rsp = t253;

    // 0x14038d572: sub rsp, 8
    rsp = t254;

    // 0x14196c0a5: mov rax, qword ptr [r12]
    rax = v7954;

    // 0x14196c0b3: add rcx, rax
    rcx = t255;

    // 0x14196c0c4: add rdx, rax
    rdx = t256;

    // 0x14196c0cf: add rcx, qword ptr [r12 + 0xc0]
    rcx = t257;

    // 0x14196c0e1: add rax, rcx
    rax = t258;

    // 0x1421c9bcc: push rbp
    rsp = t259;

    // 0x1421c9bcd: mov rbp, rsp
    rbp = v9228;

    // 0x1421c9bd0: sub rsp, 0xa8
    rsp = t260;

    // 0x1421c9bd7: mov rax, qword ptr [r12 + 0xa8]
    rax = v8037;

    // 0x1421c9c00: imul r15, rax
    r15 = t261;

    // 0x1421c9c09: mov edx, r15d
    rdx = t262;

    // 0x1421c9c0c: and edx, ecx
    rdx = t263;

    // 0x1421c9c0e: lea eax, [r15 + 0x60]
    rax = t264;

    // 0x1421c9c12: and eax, ecx
    rax = t265;

    // 0x1421c9c14: mov rsi, r15
    rsi = v9280;

    // 0x1421c9c1e: shr rsi, 0x16
    rsi = t266;

    // 0x1421c9c22: mov edi, esi
    rdi = t267;

    // 0x1421c9c24: and edi, ecx
    rdi = t268;

    // 0x1421c9c28: adc esi, 0
    rsi = t269;

    // 0x1421c9c2b: and ecx, esi
    rcx = t270;

    // 0x1421c9c2d: shl rsi, 0x16
    rsi = t271;

    // 0x1421c9c31: or rax, rsi
    rax = t272;

    // 0x1421c9c34: mov rdx, r15
    rdx = v9280;

    // 0x1421c9c37: shr rdx, 0x2c
    rdx = t273;

    // 0x1421c9c3d: adc edx, 0
    rdx = t274;

    // 0x1421c9c40: mov r15, qword ptr [r12 + 0x198]
    r15 = v9189;

    // 0x1421c9c48: shl rdx, 0x2c
    rdx = t275;

    // 0x1421c9c56: and rcx, rax
    rcx = t276;

    // 0x1421c9c59: or rcx, rdx
    rcx = t277;

    // 0x1421c9c5c: mov rbx, rcx
    rbx = v9422;

    // 0x1421c9c72: seta al
    rax = t278;

    // 0x1421c9c7f: xor rsi, r15
    rsi = t279;

    // 0x1421c9c9d: mov r8, rcx
    r8 = v9479;

    // 0x1421c9ca0: mov r9, rcx
    r9 = v9479;

    // 0x1421c9ca3: xor r8, rdi
    r8 = v9483;

    // 0x1421c9caa: mov rcx, r8
    rcx = v9496;

    // 0x1421c9cb1: mov rdx, r8
    rdx = v9496;

    // 0x1421c9cc5: add rcx, rsi
    rcx = t280;

    // 0x1421c9cdd: mov rdi, r9
    rdi = v9487;

    // 0x1421c9ce0: mov r10, r9
    r10 = v9487;

    // 0x1421c9ce3: xor rdi, rsi
    rdi = v9557;

    // 0x1421c9cea: mov rcx, rdi
    rcx = v9570;

    // 0x1421c9cf1: mov r8, rdi
    r8 = v9570;

    // 0x1421c9d1c: xor r9, r8
    r9 = v9627;

    // 0x1421c9d23: mov rcx, r9
    rcx = v9636;

    // 0x1421c9d2a: mov rdi, r9
    rdi = v9636;

    // 0x1421c9d48: mov r9, r10
    r9 = v9561;

    // 0x1421c9d4b: mov r11, r10
    r11 = v9561;

    // 0x1421c9d55: xor r9, r8
    r9 = v9683;

    // 0x1421c9d5c: mov rcx, r9
    rcx = v9707;

    // 0x1421c9d63: mov r10, r9
    r10 = v9707;

    // 0x1421c9d91: lea rdi, [rbp - 0xa8]
    rdi = t281;

    // 0x1421c9d98: sub rdi, rbx
    rdi = t282;

    // 0x1421c9d9b: imul rdi, rax
    rdi = t283;

    // 0x1421c9db6: mov r10, r11
    r10 = v9687;

    // 0x1421c9db9: xor r10, r9
    r10 = v9813;

    // 0x1421c9dc0: mov rcx, r10
    rcx = v9824;

    // 0x1421c9dc7: mov r11, r10
    r11 = v9824;

    // 0x1421c9df6: mov r11, rcx
    r11 = v9892;

    // 0x1421c9e03: mov rdi, r13
    rdi = v9263;

    // 0x1421c9e06: xor rdi, rdx
    rdi = v9898;

    // 0x1421c9e0d: mov rcx, rdi
    rcx = v9909;

    // 0x1421c9e14: mov rsi, rdi
    rsi = v9909;

    // 0x1421c9e2b: mov r10, r13
    r10 = v9263;

    // 0x1421c9e2e: xor r10, r9
    r10 = v9945;

    // 0x1421c9e35: mov rcx, r10
    rcx = v9956;

    // 0x1421c9e3c: mov rdi, r10
    rdi = v9956;

    // 0x1421c9e43: shr rdi, cl
    rdi = v9971;

    // 0x1421c9e5e: mov r9, r13
    r9 = v9263;

    // 0x1421c9e61: xor r9, rdx
    r9 = v10007;

    // 0x1421c9e68: mov rcx, r9
    rcx = v10018;

    // 0x1421c9e6f: mov r10, r9
    r10 = v10018;

    // 0x1421c9e9d: mov edi, r15d
    rdi = t284;

    // 0x1421c9ea0: and edi, eax
    rdi = t285;

    // 0x1421c9eb0: sub r9, r11
    r9 = v10105;

    // 0x1421c9eb3: mov r8, r11
    r8 = v9896;

    // 0x1421c9ec1: imul r9, rdi
    r9 = t286;

    // 0x1421c9ed5: mov r10, r13
    r10 = v9263;

    // 0x1421c9edc: xor r10, rdi
    r10 = v10149;

    // 0x1421c9ee3: mov rcx, r10
    rcx = v10171;

    // 0x1421c9eea: mov r11, r10
    r11 = v10171;

    // 0x1421c9f1a: mov r10, rcx
    r10 = v10241;

    // 0x1421c9f2b: mov rdx, r13
    rdx = v9263;

    // 0x1421c9f2e: xor rdx, rax
    rdx = v10261;

    // 0x1421c9f35: mov rcx, rdx
    rcx = v10272;

    // 0x1421c9f3c: mov rdi, rdx
    rdi = v10272;

    // 0x1421c9f50: add r8, r9
    r8 = v10136;

    // 0x1421c9f53: sub rdi, r8
    rdi = t287;

    // 0x1421c9f60: add r12, rdi
    r12 = t288;

    // 0x1421c9f74: seta al
    rax = t289;

    // 0x1421c9f77: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9145;

    // 0x1421c9f7b: mov rsi, qword ptr [rcx + 0xe8]
    rsi = v2051;

    // 0x1421c9f8c: mov r10, rsi
    r10 = v10363;

    // 0x1421c9f8f: xor r10, rdx
    r10 = t290;

    // 0x1421c9f92: imul r10, rdx
    r10 = t291;

    // 0x1421c9f96: mov rcx, r10
    rcx = v10376;

    // 0x1421c9f99: shr rcx, 0x3c
    rcx = t292;

    // 0x1421c9f9d: mov rdi, r10
    rdi = v10376;

    // 0x1421c9fa0: shr rdi, 0x20
    rdi = t293;

    // 0x1421c9fa4: shr rdi, cl
    rdi = t294;

    // 0x1421c9fa7: xor rdi, r10
    rdi = t295;

    // 0x1421c9faa: imul rdi, rdx
    rdi = t296;

    // 0x1421c9fb8: mov r11, rsi
    r11 = v10363;

    // 0x1421c9fbb: xor r11, r10
    r11 = t297;

    // 0x1421c9fbe: imul r11, r10
    r11 = t298;

    // 0x1421c9fc2: mov rcx, r11
    rcx = v10427;

    // 0x1421c9fc5: shr rcx, 0x3c
    rcx = t299;

    // 0x1421c9fc9: mov rdx, r11
    rdx = v10427;

    // 0x1421c9fcc: shr rdx, 0x20
    rdx = t300;

    // 0x1421c9fd0: shr rdx, cl
    rdx = t301;

    // 0x1421c9fd3: xor rdx, r11
    rdx = t302;

    // 0x1421c9fd6: imul rdx, r10
    rdx = t303;

    // 0x1421c9fda: xor rdx, rdi
    rdx = t304;

    // 0x1421c9fe7: mov r11, rsi
    r11 = v10363;

    // 0x1421c9fea: xor r11, r10
    r11 = t305;

    // 0x1421c9fed: imul r11, r10
    r11 = t306;

    // 0x1421c9ff1: mov rcx, r11
    rcx = v10485;

    // 0x1421c9ff4: shr rcx, 0x3c
    rcx = t307;

    // 0x1421c9ff8: mov rbx, r11
    rbx = v10485;

    // 0x1421c9ffb: shr rbx, 0x20
    rbx = t308;

    // 0x1421c9fff: shr rbx, cl
    rbx = t309;

    // 0x1421ca00c: xor rcx, rdx
    rcx = t310;

    // 0x1421ca00f: xor rbx, r11
    rbx = t311;

    // 0x1421ca012: imul rbx, r10
    rbx = t312;

    // 0x1421ca016: xor rbx, rdi
    rbx = t313;

    // 0x1421ca023: xor rdx, rbx
    rdx = t314;

    // 0x1421ca026: mov ebx, r15d
    rbx = t315;

    // 0x1421ca029: and bl, al
    rbx = t316;

    // 0x1421ca02b: mov r10, r8
    r10 = v10319;

    // 0x1421ca02e: add r10, r12
    r10 = v10560;

    // 0x1421ca03f: sub r8, r10
    r8 = t317;

    // 0x1421ca042: movzx r10d, bl
    r10 = t318;

    // 0x1421ca04a: imul r8, r10
    r8 = t319;

    // 0x1421ca04e: or rdx, rcx
    rdx = t320;

    // 0x1421ca051: sete dl
    rdx = t321;

    // 0x1421ca05e: mov r11, rsi
    r11 = v10363;

    // 0x1421ca061: xor r11, r10
    r11 = t322;

    // 0x1421ca064: imul r11, r10
    r11 = t323;

    // 0x1421ca068: mov rcx, r11
    rcx = v10630;

    // 0x1421ca06b: shr rcx, 0x3c
    rcx = t324;

    // 0x1421ca06f: mov rbx, r11
    rbx = v10630;

    // 0x1421ca072: shr rbx, 0x20
    rbx = t325;

    // 0x1421ca076: shr rbx, cl
    rbx = t326;

    // 0x1421ca079: xor rbx, r11
    rbx = t327;

    // 0x1421ca07c: imul rbx, r10
    rbx = t328;

    // 0x1421ca080: and dl, al
    rdx = t329;

    // 0x1421ca082: xor rbx, rdi
    rbx = t330;

    // 0x1421ca097: sete cl
    rcx = t331;

    // 0x1421ca09a: movzx eax, dl
    rax = t332;

    // 0x1421ca09d: and ecx, eax
    rcx = t333;

    // 0x1421ca09f: mov r10, rcx
    r10 = v10703;

    // 0x1421ca0b0: xor rsi, rax
    rsi = t334;

    // 0x1421ca0b3: imul rsi, rax
    rsi = t335;

    // 0x1421ca0b7: mov rcx, rsi
    rcx = v10732;

    // 0x1421ca0ba: shr rcx, 0x3c
    rcx = t336;

    // 0x1421ca0be: mov rdx, rsi
    rdx = v10732;

    // 0x1421ca0c1: shr rdx, 0x20
    rdx = t337;

    // 0x1421ca0c5: shr rdx, cl
    rdx = t338;

    // 0x1421ca0c8: xor rdx, rsi
    rdx = t339;

    // 0x1421ca0cb: imul rdx, rax
    rdx = t340;

    // 0x1421ca0cf: xor rdx, rdi
    rdx = t341;

    // 0x1421ca0d2: add r12, r9
    r12 = v10136;

    // 0x1421ca0d9: sub rdx, qword ptr [rbp - 0x48]
    rdx = v10772;

    // 0x1421ca0dd: mov rax, rdx
    rax = v10798;

    // 0x1421ca0e0: sub rax, r12
    rax = t342;

    // 0x1421ca0e7: sub rax, r8
    rax = t343;

    // 0x1421ca0f4: add rsi, rax
    rsi = t344;

    // 0x1421ca0f7: imul rsi, r10
    rsi = t345;

    // 0x1421ca10c: mov rax, r15
    rax = v9404;

    // 0x1421ca113: seta r13b
    r13 = t346;

    // 0x1421ca121: mov r15, qword ptr [rbp - 0x60]
    r15 = v9263;

    // 0x1421ca125: mov rdi, r15
    rdi = v10887;

    // 0x1421ca128: xor rdi, r9
    rdi = v10885;

    // 0x1421ca12f: mov rcx, rdi
    rcx = v10898;

    // 0x1421ca136: mov r11, rdi
    r11 = v10898;

    // 0x1421ca140: mov rcx, qword ptr [rbp - 0x30]
    rcx = v9145;

    // 0x1421ca144: mov r14, qword ptr [rcx]
    r14 = v9168;

    // 0x1421ca155: mov rcx, qword ptr [rbp - 0x28]
    rcx = v9527;

    // 0x1421ca159: mov r10, qword ptr [rbp - 0x18]
    r10 = v9422;

    // 0x1421ca15d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v9782;

    // 0x1421ca165: lea rcx, [r8 + rsi]
    rcx = t347;

    // 0x1421ca16d: mov rsi, qword ptr [rbp - 0x40]
    rsi = v10562;

    // 0x1421ca171: add rcx, rsi
    rcx = t348;

    // 0x1421ca17e: sub rsi, rcx
    rsi = t349;

    // 0x1421ca181: mov r12, rsi
    r12 = v10986;

    // 0x1421ca195: mov r8, r15
    r8 = v10887;

    // 0x1421ca198: xor r8, rdi
    r8 = v11007;

    // 0x1421ca19f: mov rcx, r8
    rcx = v11018;

    // 0x1421ca1a6: mov rsi, r8
    rsi = v11018;

    // 0x1421ca1c4: mov r8, r15
    r8 = v10887;

    // 0x1421ca1c7: xor r8, rdi
    r8 = v11065;

    // 0x1421ca1ce: mov rcx, r8
    rcx = v11076;

    // 0x1421ca1d5: mov r10, r8
    r10 = v11076;

    // 0x1421ca203: mov ebx, eax
    rbx = t350;

    // 0x1421ca205: and bl, r13b
    rbx = t351;

    // 0x1421ca208: movzx edi, bl
    rdi = t352;

    // 0x1421ca20f: imul r12, rdi
    r12 = t353;

    // 0x1421ca21a: sete r12b
    r12 = t354;

    // 0x1421ca228: mov rdi, r15
    rdi = v10887;

    // 0x1421ca22b: xor rdi, rsi
    rdi = v11190;

    // 0x1421ca232: mov rcx, rdi
    rcx = v11201;

    // 0x1421ca239: mov r8, rdi
    r8 = v11201;

    // 0x1421ca24a: and r12b, r13b
    r12 = t354;

    // 0x1421ca268: mov r10, qword ptr [rbp - 0x48]
    r10 = v9896;

    // 0x1421ca26c: sub r13, r10
    r13 = v11274;

    // 0x1421ca26f: mov rcx, qword ptr [rbp - 8]
    rcx = v10593;

    // 0x1421ca273: imul r13, rcx
    r13 = t355;

    // 0x1421ca277: sub rdx, r13
    rdx = t356;

    // 0x1421ca284: add rax, rdx
    rax = t357;

    // 0x1421ca287: mov rdx, qword ptr [rbp - 0x68]
    rdx = v10703;

    // 0x1421ca28b: imul rax, rdx
    rax = t358;

    // 0x1421ca293: mov rax, rdx
    rax = v11310;

    // 0x1421ca296: or rax, rcx
    rax = t359;

    // 0x1421ca299: mov rcx, qword ptr [rbp - 0x38]
    rcx = v10087;

    // 0x1421ca29d: or rcx, qword ptr [rbp - 0x20]
    rcx = v11336;

    // 0x1421ca2a5: mov rdx, rax
    rdx = v11329;

    // 0x1421ca2ac: or rdx, rcx
    rdx = t360;

    // 0x1421ca2af: mov r9, rdx
    r9 = v11369;

    // 0x1421ca2d2: xor r15, rdi
    r15 = v11399;

    // 0x1421ca2d9: mov rcx, r15
    rcx = v11408;

    // 0x1421ca2e0: mov rsi, r15
    rsi = v11408;

    // 0x1421ca304: mov r15, qword ptr [rbp - 0x58]
    r15 = v9404;

    // 0x1421ca308: xor r12, r15
    r12 = t361;

    // 0x1421ca315: xor rdi, r15
    rdi = t362;

    // 0x1421ca318: sub rdi, r12
    rdi = t363;

    // 0x1421ca325: add r8, rdi
    r8 = t364;

    // 0x1421ca328: add r10, r14
    r10 = v10929;

    // 0x1421ca32b: imul r8, rax
    r8 = t365;

    // 0x1421ca32f: sub r14, r12
    r14 = t366;

    // 0x1421ca332: sub r14, r8
    r14 = t367;

    // 0x1421ca33f: add rdi, r14
    rdi = t368;

    // 0x1421ca342: add r14, rsi
    r14 = t369;

    // 0x1421ca345: sub rsi, qword ptr [rbp - 0x40]
    rsi = t370;

    // 0x1421ca349: sub rsi, qword ptr [rbp - 0x70]
    rsi = t371;

    // 0x1421ca34d: sub rsi, qword ptr [rbp - 0x78]
    rsi = t372;

    // 0x1421ca351: mov r11, qword ptr [rbp - 0x10]
    r11 = v11166;

    // 0x1421ca355: sub rsi, r11
    rsi = t373;

    // 0x1421ca362: add rax, rsi
    rax = t374;

    // 0x1421ca365: mov rcx, qword ptr [rbp - 0x80]
    rcx = v10779;

    // 0x1421ca369: add rcx, r10
    rcx = t375;

    // 0x1421ca36c: add rcx, qword ptr [rbp - 0x28]
    rcx = t376;

    // 0x1421ca370: add rcx, r11
    rcx = t377;

    // 0x1421ca373: mov r15, rbx
    r15 = v11439;

    // 0x1421ca384: add rcx, rsi
    rcx = t378;

    // 0x1421ca387: add rcx, rax
    rcx = v11626;

    // 0x1421ca38a: mov rbx, rcx
    rbx = v11634;

    // 0x1421ca38d: mov r11, qword ptr [rbp - 0xa0]
    r11 = v9250;

    // 0x1421ca394: imul r9, r11
    r9 = t379;

    // 0x1421ca3a2: imul rax, r9
    rax = t380;

    // 0x1421ca3a6: add rax, qword ptr [rbp - 0x98]
    rax = t381;

    // 0x1421ca3ad: mov rcx, qword ptr [rbp - 0x18]
    rcx = v11153;

    // 0x1421ca3b1: imul rdi, rcx
    rdi = t382;

    // 0x1421ca3b5: sub r14, rdi
    r14 = t383;

    // 0x1421ca3c2: add rsi, r14
    rsi = t384;

    // 0x1421ca3c9: mov r14, r15
    r14 = v11618;

    // 0x1421ca3cc: or r14, rcx
    r14 = v11664;

    // 0x1421ca3d9: imul rcx, r11
    rcx = t385;

    // 0x1421ca3e7: imul r9, r15
    r9 = t386;

    // 0x1421ca3eb: add r9, rcx
    r9 = t387;

    // 0x1421ca3ee: imul r9, r14
    r9 = t388;

    // 0x1421ca3f2: add r9, rax
    r9 = t389;

    // 0x1421ca3f5: mov r11, qword ptr [rbp - 0x30]
    r11 = v9145;

    // 0x1421ca411: add rax, qword ptr [rbp - 0x90]
    rax = v9561;

    // 0x1421ca426: add rdx, qword ptr [rbp - 0x20]
    rdx = v11384;

    // 0x1421ca42e: add rdx, rax
    rdx = v11763;

    // 0x1421ca438: add r8, r12
    r8 = t390;

    // 0x1421ca43b: add r8, rdi
    r8 = t391;

    // 0x1421ca448: add rax, r8
    rax = t392;

    // 0x1421ca44b: add rax, rsi
    rax = v11826;

    // 0x1421ca455: mov r12, r11
    r12 = v11733;

    // 0x1421ca458: mov rsi, qword ptr [rbp - 0x88]
    rsi = v10931;

    // 0x1421ca45f: add r10, rsi
    r10 = t393;

    // 0x1421ca462: add r10, r13
    r10 = t394;

    // 0x1421ca46f: add rax, r10
    rax = t395;

    // 0x1421ca472: add rax, qword ptr [rbp - 0x50]
    rax = t396;

    // 0x1421ca487: mov rdx, qword ptr [rbp - 0x38]
    rdx = v11338;

    // 0x1421ca48b: imul rax, rdx
    rax = t397;

    // 0x1421ca499: imul rdx, rcx
    rdx = t398;

    // 0x1421ca4a7: add rcx, rdx
    rcx = t399;

    // 0x1421ca4aa: imul rcx, qword ptr [rbp - 8]
    rcx = t400;

    // 0x1421ca4af: sub rdx, rcx
    rdx = t401;

    // 0x1421ca4bc: add rdx, rdi
    rdx = t402;

    // 0x1421ca4bf: add rdx, 0xcb920
    rdx = t403;

    // 0x1421ca4c6: imul rdx, r14
    rdx = t404;

    // 0x1421ca4ca: add rax, rsi
    rax = t405;

    // 0x1421ca4cd: add rax, rcx
    rax = t406;

    // 0x1421ca4d0: add rax, rdx
    rax = t407;

    // 0x1421ca4dd: add rcx, rax
    rcx = t408;

    // 0x1421ca4e0: add rcx, rbx
    rcx = t409;

    // 0x1421ca4e3: add rsp, 0xa8
    rsp = t410;

    // 0x1421ca4ea: pop rbp
    rbp = v8322;
    rsp = t411;

    // 0x14038fd43: mov rsp, r12
    rsp = v11853;

    // 0x14038fd46: call 0x14038d18e
    rsp = t412;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v2048;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v2050;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v2051;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v11789;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = 0x0;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v2049;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14038d273: ret
    rsp = t413;

    // 0x14038fd4b: lea rsp, [rsp + 0x1c0]
    rsp = t414;

    // 0x14038fd53: ret
    rsp = t415;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t416;
    *(uint8_t*)0x7fff001fee4e = t417;
    *(uint8_t*)0x7fff001fee4d = t418;
    *(uint8_t*)0x7fff001fee4c = t419;
    *(uint8_t*)0x7fff001fee4b = t420;
    *(uint8_t*)0x7fff001fee4a = t421;
    *(uint8_t*)0x7fff001fee49 = t422;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t423;
    *(uint8_t*)0x7fff001fee76 = t424;
    *(uint8_t*)0x7fff001fee75 = t425;
    *(uint8_t*)0x7fff001fee74 = t426;
    *(uint8_t*)0x7fff001fee73 = t427;
    *(uint8_t*)0x7fff001fee72 = t428;
    *(uint8_t*)0x7fff001fee71 = t429;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t430;
    *(uint8_t*)0x7fff001fee96 = t431;
    *(uint8_t*)0x7fff001fee95 = t432;
    *(uint8_t*)0x7fff001fee94 = t433;
    *(uint8_t*)0x7fff001fee93 = t434;
    *(uint8_t*)0x7fff001fee92 = t435;
    *(uint8_t*)0x7fff001fee91 = t436;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t437;
    *(uint8_t*)0x7fff001feece = t438;
    *(uint8_t*)0x7fff001feecd = t439;
    *(uint8_t*)0x7fff001feecc = t440;
    *(uint8_t*)0x7fff001feecb = t441;
    *(uint8_t*)0x7fff001feeca = t442;
    *(uint8_t*)0x7fff001feec9 = t443;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t444;
    *(uint8_t*)0x7fff001fee26 = t445;
    *(uint8_t*)0x7fff001fee25 = t446;
    *(uint8_t*)0x7fff001fee24 = t447;
    *(uint8_t*)0x7fff001fee23 = t448;
    *(uint8_t*)0x7fff001fee22 = t449;
    *(uint8_t*)0x7fff001fee21 = t450;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t451;
    *(uint8_t*)0x7fff001fef2e = t452;
    *(uint8_t*)0x7fff001fef2d = t453;
    *(uint8_t*)0x7fff001fef2c = t454;
    *(uint8_t*)0x7fff001fef2b = t455;
    *(uint8_t*)0x7fff001fef2a = t456;
    *(uint8_t*)0x7fff001fef29 = t457;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t458;
    *(uint8_t*)0x7fff001fef3e = t459;
    *(uint8_t*)0x7fff001fef3d = t460;
    *(uint8_t*)0x7fff001fef3c = t461;
    *(uint8_t*)0x7fff001fef3b = t462;
    *(uint8_t*)0x7fff001fef3a = t463;
    *(uint8_t*)0x7fff001fef39 = t464;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t465;
    *(uint8_t*)0x7fff001fef46 = t466;
    *(uint8_t*)0x7fff001fef45 = t467;
    *(uint8_t*)0x7fff001fef44 = t468;
    *(uint8_t*)0x7fff001fef43 = t469;
    *(uint8_t*)0x7fff001fef42 = t470;
    *(uint8_t*)0x7fff001fef41 = t471;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t472;
    *(uint8_t*)0x7fff001fef66 = t473;
    *(uint8_t*)0x7fff001fef65 = t474;
    *(uint8_t*)0x7fff001fef64 = t475;
    *(uint8_t*)0x7fff001fef63 = t476;
    *(uint8_t*)0x7fff001fef62 = t477;
    *(uint8_t*)0x7fff001fef61 = t478;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t479;
    *(uint8_t*)0x7fff001fef96 = t480;
    *(uint8_t*)0x7fff001fef95 = t481;
    *(uint8_t*)0x7fff001fef94 = t482;
    *(uint8_t*)0x7fff001fef93 = t483;
    *(uint8_t*)0x7fff001fef92 = t484;
    *(uint8_t*)0x7fff001fef91 = t485;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t486;
    *(uint8_t*)0x7fff001fef9e = t487;
    *(uint8_t*)0x7fff001fef9d = t488;
    *(uint8_t*)0x7fff001fef9c = t489;
    *(uint8_t*)0x7fff001fef9b = t490;
    *(uint8_t*)0x7fff001fef9a = t491;
    *(uint8_t*)0x7fff001fef99 = t492;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t493;
    *(uint8_t*)0x7fff001fefb6 = t494;
    *(uint8_t*)0x7fff001fefb5 = t495;
    *(uint8_t*)0x7fff001fefb4 = t496;
    *(uint8_t*)0x7fff001fefb3 = t497;
    *(uint8_t*)0x7fff001fefb2 = t498;
    *(uint8_t*)0x7fff001fefb1 = t499;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140436ef9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1423f2aee: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1423f2aff: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1421c9bcc: push rbp
    *(uint8_t*)0x7fff001fee37 = t472;
    *(uint8_t*)0x7fff001fee36 = t473;
    *(uint8_t*)0x7fff001fee35 = t474;
    *(uint8_t*)0x7fff001fee34 = t475;
    *(uint8_t*)0x7fff001fee33 = t476;
    *(uint8_t*)0x7fff001fee32 = t477;
    *(uint8_t*)0x7fff001fee31 = t478;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1421c9bdf: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v2792;

    // 0x1421c9bee: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v2673;

    // 0x1421c9c17: mov qword ptr [rbp - 0x98], r15
    *(uint64_t*)0x7fff001fed98 = v2822;

    // 0x1421c9c26: cmp eax, edx
    *(bytes<0>*)<sym> = 0x60;

    // 0x1421c9c3b: cmp ecx, edi
    *(bytes<0>*)<sym> = 0x0;

    // 0x1421c9c5f: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v2955;

    // 0x1421c9c6f: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x863b501d5b451372;

    // 0x1421c9cc8: mov qword ptr [rbp - 0x28], rcx
    *(uint64_t*)0x7fff001fee08 = v3060;

    // 0x1421c9d4e: mov qword ptr [rbp - 0x90], r10
    *(uint64_t*)0x7fff001feda0 = v3094;

    // 0x1421c9d9f: mov qword ptr [rbp - 0x10], rdi
    *(uint64_t*)0x7fff001fee20 = v3315;

    // 0x1421c9de5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7700640ee6659b15;

    // 0x1421c9ea2: mov qword ptr [rbp - 0x38], rdi
    *(uint64_t*)0x7fff001fedf8 = v3618;

    // 0x1421c9eb6: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v3429;

    // 0x1421c9ed8: mov qword ptr [rbp - 0x60], r13
    *(uint64_t*)0x7fff001fedd0 = v2805;

    // 0x1421c9f0a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x945bc594975cbe6c;

    // 0x1421c9f1d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v3772;

    // 0x1421c9f71: cmp r15, rax
    *(bytes<0>*)<sym> = 0x140dcd265e512a7c;

    // 0x1421ca031: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v4092;

    // 0x1421ca046: mov qword ptr [rbp - 8], r10
    *(uint64_t*)0x7fff001fee28 = v4121;

    // 0x1421ca08f: cmp rbx, rax
    *(bytes<0>*)<sym> = t500;

    // 0x1421ca09a: movzx eax, dl
    *(bytes<0>*)<sym> = t501;
    *(bytes<0>*)<sym> = t502;

    // 0x1421ca09d: and ecx, eax
    *(bytes<0>*)<sym> = t503;

    // 0x1421ca0a2: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t504;
    *(uint8_t*)0x7fff001fedce = t505;
    *(uint8_t*)0x7fff001fedcd = t506;
    *(uint8_t*)0x7fff001fedcc = t507;
    *(uint8_t*)0x7fff001fedcb = t508;
    *(uint8_t*)0x7fff001fedca = t509;
    *(uint8_t*)0x7fff001fedc9 = t510;
    *(uint64_t*)0x7fff001fedc8 = v4231;

    // 0x1421ca0d5: mov qword ptr [rbp - 0x80], r12
    *(uint64_t*)0x7fff001fedb0 = v4307;

    // 0x1421ca0e3: mov qword ptr [rbp - 0x70], r8
    *(uint64_t*)0x7fff001fedc0 = v4134;

    // 0x1421ca0fb: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t511;
    *(uint8_t*)0x7fff001fedbe = t512;
    *(uint8_t*)0x7fff001fedbd = t513;
    *(uint8_t*)0x7fff001fedbc = t514;
    *(uint8_t*)0x7fff001fedbb = t515;
    *(uint8_t*)0x7fff001fedba = t516;
    *(uint8_t*)0x7fff001fedb9 = t517;
    *(uint64_t*)0x7fff001fedb8 = v4373;

    // 0x1421ca109: cmp r15, rax
    *(bytes<0>*)<sym> = 0x1ae95d4d16a8d4e;

    // 0x1421ca10f: mov qword ptr [rbp - 0x58], r15
    *(uint64_t*)0x7fff001fedd8 = v2937;

    // 0x1421ca14e: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v4459;

    // 0x1421ca161: mov qword ptr [rbx + r10], rcx
    *(uint8_t*)0x7fff001fed8f = 0x3d;
    *(uint8_t*)0x7fff001fed8e = 0x7b;
    *(uint8_t*)0x7fff001fed8d = 0x92;
    *(uint8_t*)0x7fff001fed8c = 0x93;
    *(uint8_t*)0x7fff001fed8b = 0x84;
    *(uint8_t*)0x7fff001fed8a = 0x84;
    *(uint8_t*)0x7fff001fed89 = 0xcc;
    *(uint64_t*)0x7fff001fed88 = v4472;

    // 0x1421ca169: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t518;
    *(uint8_t*)0x7fff001fee0e = t519;
    *(uint8_t*)0x7fff001fee0d = t520;
    *(uint8_t*)0x7fff001fee0c = t521;
    *(uint8_t*)0x7fff001fee0b = t522;
    *(uint8_t*)0x7fff001fee0a = t523;
    *(uint8_t*)0x7fff001fee09 = t524;
    *(uint64_t*)0x7fff001fee08 = v4489;

    // 0x1421ca20b: mov qword ptr [rbp - 0x18], rdi
    *(uint64_t*)0x7fff001fee18 = v4678;

    // 0x1421ca213: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t525;
    *(uint8_t*)0x7fff001fee26 = t526;
    *(uint8_t*)0x7fff001fee25 = t527;
    *(uint8_t*)0x7fff001fee24 = t528;
    *(uint8_t*)0x7fff001fee23 = t529;
    *(uint8_t*)0x7fff001fee22 = t530;
    *(uint8_t*)0x7fff001fee21 = t531;
    *(uint64_t*)0x7fff001fee20 = v4691;

    // 0x1421ca25c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe03fc45b8fcce9be;

    // 0x1421ca28f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t532;
    *(uint8_t*)0x7fff001fede6 = t533;
    *(uint8_t*)0x7fff001fede5 = t534;
    *(uint8_t*)0x7fff001fede4 = t535;
    *(uint8_t*)0x7fff001fede3 = t536;
    *(uint8_t*)0x7fff001fede2 = t537;
    *(uint8_t*)0x7fff001fede1 = t538;
    *(uint64_t*)0x7fff001fede0 = v4837;

    // 0x1421ca2a1: mov qword ptr [rbp - 0x38], rcx
    *(uint64_t*)0x7fff001fedf8 = v4863;

    // 0x1421ca2a8: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t539;
    *(uint8_t*)0x7fff001fee2e = t540;
    *(uint8_t*)0x7fff001fee2d = t541;
    *(uint8_t*)0x7fff001fee2c = t542;
    *(uint8_t*)0x7fff001fee2b = t543;
    *(uint8_t*)0x7fff001fee2a = t544;
    *(uint8_t*)0x7fff001fee29 = t545;
    *(uint64_t*)0x7fff001fee28 = v4854;

    // 0x1421ca2c4: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v4909;

    // 0x1421ca3f9: mov qword ptr [r11], rbx
    *(uint8_t*)0x7fff001fee47 = t546;
    *(uint8_t*)0x7fff001fee46 = t547;
    *(uint8_t*)0x7fff001fee45 = t548;
    *(uint8_t*)0x7fff001fee44 = t549;
    *(uint8_t*)0x7fff001fee43 = t550;
    *(uint8_t*)0x7fff001fee42 = t551;
    *(uint8_t*)0x7fff001fee41 = t552;
    *(uint64_t*)0x7fff001fee40 = v5167;

    // 0x1421ca3fc: mov qword ptr [r11 + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = t553;
    *(uint8_t*)0x7fff001feeee = t554;
    *(uint8_t*)0x7fff001feeed = t555;
    *(uint8_t*)0x7fff001feeec = t556;
    *(uint8_t*)0x7fff001feeeb = t557;
    *(uint8_t*)0x7fff001feeea = t558;
    *(uint8_t*)0x7fff001feee9 = t559;
    *(uint64_t*)0x7fff001feee8 = v5250;

    // 0x1421ca431: mov qword ptr [r11 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v5314;

    // 0x1421ca44e: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t560;
    *(uint8_t*)0x7fff001fefde = t561;
    *(uint8_t*)0x7fff001fefdd = t562;
    *(uint8_t*)0x7fff001fefdc = t563;
    *(uint8_t*)0x7fff001fefdb = t564;
    *(uint8_t*)0x7fff001fefda = t565;
    *(uint8_t*)0x7fff001fefd9 = t566;
    *(uint64_t*)0x7fff001fefd8 = v5359;

    // 0x1421ca476: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t567;
    *(uint8_t*)0x7fff001fefe6 = t568;
    *(uint8_t*)0x7fff001fefe5 = t569;
    *(uint8_t*)0x7fff001fefe4 = t570;
    *(uint8_t*)0x7fff001fefe3 = t571;
    *(uint8_t*)0x7fff001fefe2 = t572;
    *(uint8_t*)0x7fff001fefe1 = t573;
    *(uint64_t*)0x7fff001fefe0 = v5408;

    // 0x1421c9bcc: push rbp
    *(uint8_t*)0x7fff001fee37 = t574;
    *(uint8_t*)0x7fff001fee36 = t575;
    *(uint8_t*)0x7fff001fee35 = t576;
    *(uint8_t*)0x7fff001fee34 = t577;
    *(uint8_t*)0x7fff001fee33 = t578;
    *(uint8_t*)0x7fff001fee32 = t579;
    *(uint8_t*)0x7fff001fee31 = t580;
    *(uint64_t*)0x7fff001fee30 = v5535;

    // 0x1421c9bdf: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = t581;
    *(uint8_t*)0x7fff001fed96 = t582;
    *(uint8_t*)0x7fff001fed95 = t583;
    *(uint8_t*)0x7fff001fed94 = t584;
    *(uint8_t*)0x7fff001fed93 = t585;
    *(uint8_t*)0x7fff001fed92 = t586;
    *(uint8_t*)0x7fff001fed91 = t587;
    *(uint64_t*)0x7fff001fed90 = v5562;

    // 0x1421c9bee: mov qword ptr [rbp - 0x30], r12
    *(uint64_t*)0x7fff001fee00 = v5378;

    // 0x1421c9c09: mov edx, r15d
    *(bytes<0>*)<sym> = t588;

    // 0x1421c9c0c: and edx, ecx
    *(bytes<0>*)<sym> = t589;

    // 0x1421c9c0e: lea eax, [r15 + 0x60]
    *(bytes<0>*)<sym> = t590;

    // 0x1421c9c12: and eax, ecx
    *(bytes<0>*)<sym> = t591;

    // 0x1421c9c17: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fed9f = t592;
    *(uint8_t*)0x7fff001fed9e = t593;
    *(uint8_t*)0x7fff001fed9d = t594;
    *(uint8_t*)0x7fff001fed9c = t595;
    *(uint8_t*)0x7fff001fed9b = t596;
    *(uint8_t*)0x7fff001fed9a = t597;
    *(uint8_t*)0x7fff001fed99 = t598;
    *(uint64_t*)0x7fff001fed98 = v5592;

    // 0x1421c9c22: mov edi, esi
    *(bytes<0>*)<sym> = t599;

    // 0x1421c9c24: and edi, ecx
    *(bytes<0>*)<sym> = t600;

    // 0x1421c9c26: cmp eax, edx
    *(bytes<0>*)<sym> = t601;

    // 0x1421c9c28: adc esi, 0
    *(bytes<0>*)<sym> = t602;

    // 0x1421c9c2b: and ecx, esi
    *(bytes<0>*)<sym> = t603;

    // 0x1421c9c3b: cmp ecx, edi
    *(bytes<0>*)<sym> = t604;

    // 0x1421c9c3d: adc edx, 0
    *(bytes<0>*)<sym> = t605;

    // 0x1421c9c5f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = t606;
    *(uint8_t*)0x7fff001fee1e = t607;
    *(uint8_t*)0x7fff001fee1d = t608;
    *(uint8_t*)0x7fff001fee1c = t609;
    *(uint8_t*)0x7fff001fee1b = t610;
    *(uint8_t*)0x7fff001fee1a = t611;
    *(uint8_t*)0x7fff001fee19 = t612;
    *(uint64_t*)0x7fff001fee18 = v5734;

    // 0x1421c9c6f: cmp r15, rcx
    *(bytes<0>*)<sym> = t613;

    // 0x1421c9cc8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t614;
    *(uint8_t*)0x7fff001fee0e = t615;
    *(uint8_t*)0x7fff001fee0d = t616;
    *(uint8_t*)0x7fff001fee0c = t617;
    *(uint8_t*)0x7fff001fee0b = t618;
    *(uint8_t*)0x7fff001fee0a = t619;
    *(uint8_t*)0x7fff001fee09 = t620;
    *(uint64_t*)0x7fff001fee08 = v5839;

    // 0x1421c9d4e: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x0;
    *(uint8_t*)0x7fff001feda4 = 0x0;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x0;
    *(uint8_t*)0x7fff001feda1 = 0x0;
    *(uint64_t*)0x7fff001feda0 = v5873;

    // 0x1421c9d9f: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t621;
    *(uint8_t*)0x7fff001fee26 = t622;
    *(uint8_t*)0x7fff001fee25 = t623;
    *(uint8_t*)0x7fff001fee24 = t624;
    *(uint8_t*)0x7fff001fee23 = t625;
    *(uint8_t*)0x7fff001fee22 = t626;
    *(uint8_t*)0x7fff001fee21 = t627;
    *(uint64_t*)0x7fff001fee20 = v6094;

    // 0x1421c9de5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7700640ee6659b15;

    // 0x1421c9e9d: mov edi, r15d
    *(bytes<0>*)<sym> = t628;

    // 0x1421c9ea0: and edi, eax
    *(bytes<0>*)<sym> = t629;

    // 0x1421c9ea2: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fedff = t630;
    *(uint8_t*)0x7fff001fedfe = t631;
    *(uint8_t*)0x7fff001fedfd = t632;
    *(uint8_t*)0x7fff001fedfc = t633;
    *(uint8_t*)0x7fff001fedfb = t634;
    *(uint8_t*)0x7fff001fedfa = t635;
    *(uint8_t*)0x7fff001fedf9 = t636;
    *(uint64_t*)0x7fff001fedf8 = v6399;

    // 0x1421c9eb6: mov qword ptr [rbp - 0x48], r11
    *(uint64_t*)0x7fff001fede8 = v6208;

    // 0x1421c9ed8: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v5575;

    // 0x1421c9f0a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x945bc594975cbe6c;

    // 0x1421c9f1d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6553;

    // 0x1421c9f71: cmp r15, rax
    *(bytes<0>*)<sym> = t637;

    // 0x1421ca026: mov ebx, r15d
    *(bytes<0>*)<sym> = t628;

    // 0x1421ca031: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fedf7 = t638;
    *(uint8_t*)0x7fff001fedf6 = t639;
    *(uint8_t*)0x7fff001fedf5 = t640;
    *(uint8_t*)0x7fff001fedf4 = t641;
    *(uint8_t*)0x7fff001fedf3 = t642;
    *(uint8_t*)0x7fff001fedf2 = t643;
    *(uint8_t*)0x7fff001fedf1 = t644;
    *(uint64_t*)0x7fff001fedf0 = v6874;

    // 0x1421ca042: movzx r10d, bl
    *(bytes<0>*)<sym> = t645;
    *(bytes<0>*)<sym> = t646;

    // 0x1421ca046: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee2f = t647;
    *(uint8_t*)0x7fff001fee2e = t648;
    *(uint8_t*)0x7fff001fee2d = t649;
    *(uint8_t*)0x7fff001fee2c = t650;
    *(uint8_t*)0x7fff001fee2b = t651;
    *(uint8_t*)0x7fff001fee2a = t652;
    *(uint8_t*)0x7fff001fee29 = t653;
    *(uint64_t*)0x7fff001fee28 = v6905;

    // 0x1421ca08f: cmp rbx, rax
    *(bytes<0>*)<sym> = t654;

    // 0x1421ca09a: movzx eax, dl
    *(bytes<0>*)<sym> = t655;
    *(bytes<0>*)<sym> = t656;

    // 0x1421ca09d: and ecx, eax
    *(bytes<0>*)<sym> = t657;

    // 0x1421ca0a2: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t658;
    *(uint8_t*)0x7fff001fedce = t659;
    *(uint8_t*)0x7fff001fedcd = t660;
    *(uint8_t*)0x7fff001fedcc = t661;
    *(uint8_t*)0x7fff001fedcb = t662;
    *(uint8_t*)0x7fff001fedca = t663;
    *(uint8_t*)0x7fff001fedc9 = t664;
    *(uint64_t*)0x7fff001fedc8 = v7015;

    // 0x1421ca0d5: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fedb7 = t665;
    *(uint8_t*)0x7fff001fedb6 = t666;
    *(uint8_t*)0x7fff001fedb5 = t667;
    *(uint8_t*)0x7fff001fedb4 = t668;
    *(uint8_t*)0x7fff001fedb3 = t669;
    *(uint8_t*)0x7fff001fedb2 = t670;
    *(uint8_t*)0x7fff001fedb1 = t671;
    *(uint64_t*)0x7fff001fedb0 = v7091;

    // 0x1421ca0e3: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = t672;
    *(uint8_t*)0x7fff001fedc6 = t673;
    *(uint8_t*)0x7fff001fedc5 = t674;
    *(uint8_t*)0x7fff001fedc4 = t675;
    *(uint8_t*)0x7fff001fedc3 = t676;
    *(uint8_t*)0x7fff001fedc2 = t677;
    *(uint8_t*)0x7fff001fedc1 = t678;
    *(uint64_t*)0x7fff001fedc0 = v6918;

    // 0x1421ca0fb: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t679;
    *(uint8_t*)0x7fff001fedbe = t680;
    *(uint8_t*)0x7fff001fedbd = t681;
    *(uint8_t*)0x7fff001fedbc = t682;
    *(uint8_t*)0x7fff001fedbb = t683;
    *(uint8_t*)0x7fff001fedba = t684;
    *(uint8_t*)0x7fff001fedb9 = t685;
    *(uint64_t*)0x7fff001fedb8 = v7157;

    // 0x1421ca109: cmp r15, rax
    *(bytes<0>*)<sym> = t686;

    // 0x1421ca10f: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001feddf = t687;
    *(uint8_t*)0x7fff001fedde = t688;
    *(uint8_t*)0x7fff001feddd = t689;
    *(uint8_t*)0x7fff001feddc = t690;
    *(uint8_t*)0x7fff001feddb = t691;
    *(uint8_t*)0x7fff001fedda = t692;
    *(uint8_t*)0x7fff001fedd9 = t693;
    *(uint64_t*)0x7fff001fedd8 = v5716;

    // 0x1421ca14e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x1;
    *(uint8_t*)0x7fff001fedab = 0x40;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x3d;
    *(uint64_t*)0x7fff001feda8 = v7243;

    // 0x1421ca161: mov qword ptr [rbx + r10], rcx
    *(uint8_t*)0x7fff001ff067 = t694;
    *(uint8_t*)0x7fff001ff066 = t695;
    *(uint8_t*)0x7fff001ff065 = t696;
    *(uint8_t*)0x7fff001ff064 = t697;
    *(uint8_t*)0x7fff001ff063 = t698;
    *(uint8_t*)0x7fff001ff062 = t699;
    *(uint8_t*)0x7fff001ff061 = t700;
    *(uint64_t*)0x7fff001ff060 = v7256;

    // 0x1421ca169: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = t701;
    *(uint8_t*)0x7fff001fee0e = t702;
    *(uint8_t*)0x7fff001fee0d = t703;
    *(uint8_t*)0x7fff001fee0c = t704;
    *(uint8_t*)0x7fff001fee0b = t705;
    *(uint8_t*)0x7fff001fee0a = t706;
    *(uint8_t*)0x7fff001fee09 = t707;
    *(uint64_t*)0x7fff001fee08 = v7273;

    // 0x1421ca203: mov ebx, eax
    *(bytes<0>*)<sym> = t708;

    // 0x1421ca208: movzx edi, bl
    *(bytes<0>*)<sym> = t709;
    *(bytes<0>*)<sym> = t710;

    // 0x1421ca20b: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee1f = t711;
    *(uint8_t*)0x7fff001fee1e = t712;
    *(uint8_t*)0x7fff001fee1d = t713;
    *(uint8_t*)0x7fff001fee1c = t714;
    *(uint8_t*)0x7fff001fee1b = t715;
    *(uint8_t*)0x7fff001fee1a = t716;
    *(uint8_t*)0x7fff001fee19 = t717;
    *(uint64_t*)0x7fff001fee18 = v7465;

    // 0x1421ca213: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee27 = t718;
    *(uint8_t*)0x7fff001fee26 = t719;
    *(uint8_t*)0x7fff001fee25 = t720;
    *(uint8_t*)0x7fff001fee24 = t721;
    *(uint8_t*)0x7fff001fee23 = t722;
    *(uint8_t*)0x7fff001fee22 = t723;
    *(uint8_t*)0x7fff001fee21 = t724;
    *(uint64_t*)0x7fff001fee20 = v7478;

    // 0x1421ca25c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe03fc45b8fcce9be;

    // 0x1421ca28f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = t725;
    *(uint8_t*)0x7fff001fede6 = t726;
    *(uint8_t*)0x7fff001fede5 = t727;
    *(uint8_t*)0x7fff001fede4 = t728;
    *(uint8_t*)0x7fff001fede3 = t729;
    *(uint8_t*)0x7fff001fede2 = t730;
    *(uint8_t*)0x7fff001fede1 = t731;
    *(uint64_t*)0x7fff001fede0 = v7624;

    // 0x1421ca2a1: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t732;
    *(uint8_t*)0x7fff001fedfe = t733;
    *(uint8_t*)0x7fff001fedfd = t734;
    *(uint8_t*)0x7fff001fedfc = t735;
    *(uint8_t*)0x7fff001fedfb = t634;
    *(uint8_t*)0x7fff001fedfa = t635;
    *(uint8_t*)0x7fff001fedf9 = t636;
    *(uint64_t*)0x7fff001fedf8 = v7650;

    // 0x1421ca2a8: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t736;
    *(uint8_t*)0x7fff001fee2e = t737;
    *(uint8_t*)0x7fff001fee2d = t738;
    *(uint8_t*)0x7fff001fee2c = t739;
    *(uint8_t*)0x7fff001fee2b = t740;
    *(uint8_t*)0x7fff001fee2a = t741;
    *(uint8_t*)0x7fff001fee29 = t742;
    *(uint64_t*)0x7fff001fee28 = v7641;

    // 0x1421ca2c4: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v7696;

    // 0x1421ca3f9: mov qword ptr [r11], rbx
    *(uint8_t*)0x7fff001fee47 = t743;
    *(uint8_t*)0x7fff001fee46 = t744;
    *(uint8_t*)0x7fff001fee45 = t745;
    *(uint8_t*)0x7fff001fee44 = t746;
    *(uint8_t*)0x7fff001fee43 = t747;
    *(uint8_t*)0x7fff001fee42 = t748;
    *(uint8_t*)0x7fff001fee41 = t749;
    *(uint64_t*)0x7fff001fee40 = v7954;

    // 0x1421ca3fc: mov qword ptr [r11 + 0xa8], r9
    *(uint8_t*)0x7fff001feeef = t750;
    *(uint8_t*)0x7fff001feeee = t751;
    *(uint8_t*)0x7fff001feeed = t752;
    *(uint8_t*)0x7fff001feeec = t753;
    *(uint8_t*)0x7fff001feeeb = t754;
    *(uint8_t*)0x7fff001feeea = t755;
    *(uint8_t*)0x7fff001feee9 = t756;
    *(uint64_t*)0x7fff001feee8 = v8037;

    // 0x1421ca431: mov qword ptr [r11 + 0xf0], rdx
    *(uint64_t*)0x7fff001fef30 = v8101;

    // 0x1421ca44e: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t757;
    *(uint8_t*)0x7fff001fefde = t758;
    *(uint8_t*)0x7fff001fefdd = t759;
    *(uint8_t*)0x7fff001fefdc = t760;
    *(uint8_t*)0x7fff001fefdb = t761;
    *(uint8_t*)0x7fff001fefda = t762;
    *(uint8_t*)0x7fff001fefd9 = t763;
    *(uint64_t*)0x7fff001fefd8 = v8146;

    // 0x1421ca476: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t764;
    *(uint8_t*)0x7fff001fefe6 = t765;
    *(uint8_t*)0x7fff001fefe5 = t766;
    *(uint8_t*)0x7fff001fefe4 = t767;
    *(uint8_t*)0x7fff001fefe3 = t768;
    *(uint8_t*)0x7fff001fefe2 = t769;
    *(uint8_t*)0x7fff001fefe1 = t770;
    *(uint64_t*)0x7fff001fefe0 = v8195;

    // 0x14038d53b: test rax, rax
    *(bytes<0>*)<sym> = v8326;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t771;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff047 = v8155;
    *(uint8_t*)0x7fff001ff046 = v8156;
    *(uint8_t*)0x7fff001ff045 = v8157;
    *(uint8_t*)0x7fff001ff044 = v8158;
    *(uint8_t*)0x7fff001ff043 = v8159;
    *(uint8_t*)0x7fff001ff042 = v8160;
    *(uint8_t*)0x7fff001ff041 = v8161;
    *(uint8_t*)0x7fff001ff03f = v2655;
    *(uint8_t*)0x7fff001ff03e = v2656;
    *(uint8_t*)0x7fff001ff03d = v2657;
    *(uint8_t*)0x7fff001ff03c = v2658;
    *(uint8_t*)0x7fff001ff03b = v2659;
    *(uint8_t*)0x7fff001ff03a = v2660;
    *(uint8_t*)0x7fff001ff039 = v2661;
    *(uint128_t*)0x7fff001ff038 = v8352;
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint8_t*)0x7fff001ff030 = 0x0;
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint128_t*)0x7fff001ff028 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t772;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff027 = v2644;
    *(uint8_t*)0x7fff001ff026 = v2645;
    *(uint8_t*)0x7fff001ff025 = v2646;
    *(uint8_t*)0x7fff001ff024 = v2647;
    *(uint8_t*)0x7fff001ff023 = v2648;
    *(uint8_t*)0x7fff001ff022 = v2649;
    *(uint8_t*)0x7fff001ff021 = v2650;
    *(uint8_t*)0x7fff001ff020 = v2651;
    *(uint8_t*)0x7fff001ff01f = v2625;
    *(uint8_t*)0x7fff001ff01e = v2626;
    *(uint8_t*)0x7fff001ff01d = v2627;
    *(uint8_t*)0x7fff001ff01c = v2628;
    *(uint8_t*)0x7fff001ff01b = v2629;
    *(uint8_t*)0x7fff001ff01a = v2630;
    *(uint8_t*)0x7fff001ff019 = v2631;
    *(uint128_t*)0x7fff001ff018 = v8413;
    *(uint8_t*)0x7fff001ff017 = 0x0;
    *(uint8_t*)0x7fff001ff016 = 0x0;
    *(uint8_t*)0x7fff001ff015 = 0x0;
    *(uint8_t*)0x7fff001ff014 = 0x0;
    *(uint8_t*)0x7fff001ff013 = 0x0;
    *(uint8_t*)0x7fff001ff012 = 0x0;
    *(uint8_t*)0x7fff001ff011 = 0x0;
    *(uint8_t*)0x7fff001ff010 = 0x0;
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint128_t*)0x7fff001ff008 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t773;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001ff007 = v2595;
    *(uint8_t*)0x7fff001ff006 = v2596;
    *(uint8_t*)0x7fff001ff005 = v2597;
    *(uint8_t*)0x7fff001ff004 = v2598;
    *(uint8_t*)0x7fff001ff003 = v2599;
    *(uint8_t*)0x7fff001ff002 = v2600;
    *(uint8_t*)0x7fff001ff001 = v2601;
    *(uint8_t*)0x7fff001ff000 = v2602;
    *(uint8_t*)0x7fff001fefff = v2584;
    *(uint8_t*)0x7fff001feffe = v2585;
    *(uint8_t*)0x7fff001feffd = v2586;
    *(uint8_t*)0x7fff001feffc = v2587;
    *(uint8_t*)0x7fff001feffb = v2588;
    *(uint8_t*)0x7fff001feffa = v2589;
    *(uint8_t*)0x7fff001feff9 = v2590;
    *(uint128_t*)0x7fff001feff8 = v8474;
    *(uint8_t*)0x7fff001feff7 = 0x0;
    *(uint8_t*)0x7fff001feff6 = 0x0;
    *(uint8_t*)0x7fff001feff5 = 0x0;
    *(uint8_t*)0x7fff001feff4 = 0x0;
    *(uint8_t*)0x7fff001feff3 = 0x0;
    *(uint8_t*)0x7fff001feff2 = 0x0;
    *(uint8_t*)0x7fff001feff1 = 0x0;
    *(uint8_t*)0x7fff001feff0 = 0x0;
    *(uint8_t*)0x7fff001fefef = 0x0;
    *(uint8_t*)0x7fff001fefee = 0x0;
    *(uint8_t*)0x7fff001fefed = 0x0;
    *(uint8_t*)0x7fff001fefec = 0x0;
    *(uint8_t*)0x7fff001fefeb = 0x0;
    *(uint8_t*)0x7fff001fefea = 0x0;
    *(uint8_t*)0x7fff001fefe9 = 0x0;
    *(uint128_t*)0x7fff001fefe8 = 0x0;
    *(uint8_t*)0x7fff001fefe7 = 0x0;
    *(uint8_t*)0x7fff001fefe6 = 0x0;
    *(uint8_t*)0x7fff001fefe5 = 0x0;
    *(uint8_t*)0x7fff001fefe4 = 0x0;
    *(uint8_t*)0x7fff001fefe3 = 0x0;
    *(uint8_t*)0x7fff001fefe2 = 0x0;
    *(uint8_t*)0x7fff001fefe1 = 0x0;
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x0;
    *(uint128_t*)0x7fff001fefd8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t774;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefd7 = v2535;
    *(uint8_t*)0x7fff001fefd6 = v2536;
    *(uint8_t*)0x7fff001fefd5 = v2537;
    *(uint8_t*)0x7fff001fefd4 = v2538;
    *(uint8_t*)0x7fff001fefd3 = v2539;
    *(uint8_t*)0x7fff001fefd2 = v2540;
    *(uint8_t*)0x7fff001fefd1 = v2541;
    *(uint8_t*)0x7fff001fefd0 = v2542;
    *(uint8_t*)0x7fff001fefcf = v2524;
    *(uint8_t*)0x7fff001fefce = v2525;
    *(uint8_t*)0x7fff001fefcd = v2526;
    *(uint8_t*)0x7fff001fefcc = v2527;
    *(uint8_t*)0x7fff001fefcb = v2528;
    *(uint8_t*)0x7fff001fefca = v2529;
    *(uint8_t*)0x7fff001fefc9 = v2530;
    *(uint128_t*)0x7fff001fefc8 = v8565;
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint8_t*)0x7fff001fefc0 = 0x0;
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t775;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefb7 = v2494;
    *(uint8_t*)0x7fff001fefb6 = v2495;
    *(uint8_t*)0x7fff001fefb5 = v2496;
    *(uint8_t*)0x7fff001fefb4 = v2497;
    *(uint8_t*)0x7fff001fefb3 = v2498;
    *(uint8_t*)0x7fff001fefb2 = v2499;
    *(uint8_t*)0x7fff001fefb1 = v2500;
    *(uint8_t*)0x7fff001fefaf = v2483;
    *(uint8_t*)0x7fff001fefae = v2484;
    *(uint8_t*)0x7fff001fefad = v2485;
    *(uint8_t*)0x7fff001fefac = v2486;
    *(uint8_t*)0x7fff001fefab = v2487;
    *(uint8_t*)0x7fff001fefaa = v2488;
    *(uint8_t*)0x7fff001fefa9 = v2489;
    *(uint128_t*)0x7fff001fefa8 = v8626;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t776;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fefa7 = v2472;
    *(uint8_t*)0x7fff001fefa6 = v2473;
    *(uint8_t*)0x7fff001fefa5 = v2474;
    *(uint8_t*)0x7fff001fefa4 = v2475;
    *(uint8_t*)0x7fff001fefa3 = v2476;
    *(uint8_t*)0x7fff001fefa2 = v2477;
    *(uint8_t*)0x7fff001fefa1 = v2478;
    *(uint8_t*)0x7fff001fef9f = v8110;
    *(uint8_t*)0x7fff001fef9e = v8111;
    *(uint8_t*)0x7fff001fef9d = v8112;
    *(uint8_t*)0x7fff001fef9c = v8113;
    *(uint8_t*)0x7fff001fef9b = v8114;
    *(uint8_t*)0x7fff001fef9a = v8115;
    *(uint8_t*)0x7fff001fef99 = v8116;
    *(uint128_t*)0x7fff001fef98 = v8657;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t777;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef97 = v2450;
    *(uint8_t*)0x7fff001fef96 = v2451;
    *(uint8_t*)0x7fff001fef95 = v2452;
    *(uint8_t*)0x7fff001fef94 = v2453;
    *(uint8_t*)0x7fff001fef93 = v2454;
    *(uint8_t*)0x7fff001fef92 = v2455;
    *(uint8_t*)0x7fff001fef91 = v2456;
    *(uint8_t*)0x7fff001fef8f = v2431;
    *(uint8_t*)0x7fff001fef8e = v2432;
    *(uint8_t*)0x7fff001fef8d = v2433;
    *(uint8_t*)0x7fff001fef8c = v2434;
    *(uint8_t*)0x7fff001fef8b = v2435;
    *(uint8_t*)0x7fff001fef8a = v2436;
    *(uint8_t*)0x7fff001fef89 = v2437;
    *(uint128_t*)0x7fff001fef88 = v8688;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint128_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x1;
    *(uint8_t*)0x7fff001fef6b = 0x40;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x3d;
    *(uint128_t*)0x7fff001fef68 = 0x140003dc3;
    *(uint8_t*)0x7fff001fef67 = 0x0;
    *(uint8_t*)0x7fff001fef66 = 0x0;
    *(uint8_t*)0x7fff001fef65 = 0x0;
    *(uint8_t*)0x7fff001fef64 = 0x0;
    *(uint8_t*)0x7fff001fef63 = 0x0;
    *(uint8_t*)0x7fff001fef62 = 0x0;
    *(uint8_t*)0x7fff001fef61 = 0x0;
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint128_t*)0x7fff001fef58 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t778;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef57 = v8059;
    *(uint8_t*)0x7fff001fef56 = v8060;
    *(uint8_t*)0x7fff001fef55 = v8061;
    *(uint8_t*)0x7fff001fef54 = v8062;
    *(uint8_t*)0x7fff001fef53 = v8063;
    *(uint8_t*)0x7fff001fef52 = v8064;
    *(uint8_t*)0x7fff001fef51 = v8065;
    *(uint8_t*)0x7fff001fef4f = v2285;
    *(uint8_t*)0x7fff001fef4e = v2286;
    *(uint8_t*)0x7fff001fef4d = v2287;
    *(uint8_t*)0x7fff001fef4c = v2288;
    *(uint8_t*)0x7fff001fef4b = v2289;
    *(uint8_t*)0x7fff001fef4a = v2290;
    *(uint8_t*)0x7fff001fef49 = v2291;
    *(uint128_t*)0x7fff001fef48 = v8809;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x0;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x0;
    *(uint128_t*)0x7fff001fef38 = 0x2;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t779;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef37 = v2233;
    *(uint8_t*)0x7fff001fef36 = v2234;
    *(uint8_t*)0x7fff001fef35 = v2235;
    *(uint8_t*)0x7fff001fef34 = v2236;
    *(uint8_t*)0x7fff001fef33 = v2237;
    *(uint8_t*)0x7fff001fef32 = v2238;
    *(uint8_t*)0x7fff001fef31 = v2239;
    *(uint8_t*)0x7fff001fef2f = v2214;
    *(uint8_t*)0x7fff001fef2e = v2215;
    *(uint8_t*)0x7fff001fef2d = v2216;
    *(uint8_t*)0x7fff001fef2c = v2217;
    *(uint8_t*)0x7fff001fef2b = v2218;
    *(uint8_t*)0x7fff001fef2a = v2219;
    *(uint8_t*)0x7fff001fef29 = v2220;
    *(uint128_t*)0x7fff001fef28 = v8870;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint8_t*)0x7fff001fef20 = 0x0;
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint128_t*)0x7fff001fef18 = 0x0;
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint8_t*)0x7fff001fef10 = 0x0;
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t780;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001fef07 = v2184;
    *(uint8_t*)0x7fff001fef06 = v2185;
    *(uint8_t*)0x7fff001fef05 = v2186;
    *(uint8_t*)0x7fff001fef04 = v2187;
    *(uint8_t*)0x7fff001fef03 = v2188;
    *(uint8_t*)0x7fff001fef02 = v2189;
    *(uint8_t*)0x7fff001fef01 = v2190;
    *(uint8_t*)0x7fff001feeff = v2165;
    *(uint8_t*)0x7fff001feefe = v2166;
    *(uint8_t*)0x7fff001feefd = v2167;
    *(uint8_t*)0x7fff001feefc = v2168;
    *(uint8_t*)0x7fff001feefb = v2169;
    *(uint8_t*)0x7fff001feefa = v2170;
    *(uint8_t*)0x7fff001feef9 = v2171;
    *(uint128_t*)0x7fff001feef8 = v8961;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x60;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x4;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x6000000004000000000000000000;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t781;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feee7 = v2143;
    *(uint8_t*)0x7fff001feee6 = v2144;
    *(uint8_t*)0x7fff001feee5 = v2145;
    *(uint8_t*)0x7fff001feee4 = v2146;
    *(uint8_t*)0x7fff001feee3 = v2147;
    *(uint8_t*)0x7fff001feee2 = v2148;
    *(uint8_t*)0x7fff001feee1 = v2149;
    *(uint8_t*)0x7fff001feee0 = v2150;
    *(uint8_t*)0x7fff001feedf = v2124;
    *(uint8_t*)0x7fff001feede = v2125;
    *(uint8_t*)0x7fff001feedd = v2126;
    *(uint8_t*)0x7fff001feedc = v2127;
    *(uint8_t*)0x7fff001feedb = v2128;
    *(uint8_t*)0x7fff001feeda = v2129;
    *(uint8_t*)0x7fff001feed9 = v2130;
    *(uint128_t*)0x7fff001feed8 = v9022;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint128_t*)0x7fff001feec8 = 0x0;
    *(uint8_t*)0x7fff001feec7 = 0x0;
    *(uint8_t*)0x7fff001feec6 = 0x0;
    *(uint8_t*)0x7fff001feec5 = 0x0;
    *(uint8_t*)0x7fff001feec4 = 0x0;
    *(uint8_t*)0x7fff001feec3 = 0x0;
    *(uint8_t*)0x7fff001feec2 = 0x0;
    *(uint8_t*)0x7fff001feec1 = 0x0;
    *(uint8_t*)0x7fff001feec0 = 0x0;
    *(uint8_t*)0x7fff001feebf = 0x0;
    *(uint8_t*)0x7fff001feebe = 0x0;
    *(uint8_t*)0x7fff001feebd = 0x0;
    *(uint8_t*)0x7fff001feebc = 0x0;
    *(uint8_t*)0x7fff001feebb = 0x0;
    *(uint8_t*)0x7fff001feeba = 0x0;
    *(uint8_t*)0x7fff001feeb9 = 0x0;
    *(uint128_t*)0x7fff001feeb8 = 0x0;

    // 0x14038d544: movups xmm0, xmmword ptr [r12 + rcx]
    *(bytes<0>*)<sym> = t782;

    // 0x14038d549: movups xmmword ptr [rdx + rcx], xmm0
    *(uint8_t*)0x7fff001feeb7 = v2075;
    *(uint8_t*)0x7fff001feeb6 = v2076;
    *(uint8_t*)0x7fff001feeb5 = v2077;
    *(uint8_t*)0x7fff001feeb4 = v2078;
    *(uint8_t*)0x7fff001feeb3 = v2079;
    *(uint8_t*)0x7fff001feeb2 = v2080;
    *(uint8_t*)0x7fff001feeb1 = v2081;
    *(uint8_t*)0x7fff001feeb0 = v2082;
    *(uint8_t*)0x7fff001feeaf = v8048;
    *(uint8_t*)0x7fff001feeae = v8049;
    *(uint8_t*)0x7fff001feead = v8050;
    *(uint8_t*)0x7fff001feeac = v8051;
    *(uint8_t*)0x7fff001feeab = v8052;
    *(uint8_t*)0x7fff001feeaa = v8053;
    *(uint8_t*)0x7fff001feea9 = v8054;
    *(uint128_t*)0x7fff001feea8 = v9113;

    // 0x14196c0b6: mov qword ptr [r12], rcx
    *(uint8_t*)0x7fff001feeaf = t783;
    *(uint8_t*)0x7fff001feeae = t784;
    *(uint8_t*)0x7fff001feead = t785;
    *(uint8_t*)0x7fff001feeac = t786;
    *(uint8_t*)0x7fff001feeab = t787;
    *(uint8_t*)0x7fff001feeaa = t788;
    *(uint8_t*)0x7fff001feea9 = t789;
    *(uint64_t*)0x7fff001feea8 = v9168;

    // 0x14196c0c7: mov qword ptr [r12 + 0x198], rdx
    *(uint8_t*)0x7fff001ff047 = t790;
    *(uint8_t*)0x7fff001ff046 = t791;
    *(uint8_t*)0x7fff001ff045 = t792;
    *(uint8_t*)0x7fff001ff044 = t793;
    *(uint8_t*)0x7fff001ff043 = t794;
    *(uint8_t*)0x7fff001ff042 = t795;
    *(uint8_t*)0x7fff001ff041 = t796;
    *(uint64_t*)0x7fff001ff040 = v9189;

    // 0x1421c9bcc: push rbp
    *(uint8_t*)0x7fff001fee97 = t797;
    *(uint8_t*)0x7fff001fee96 = t798;
    *(uint8_t*)0x7fff001fee95 = t799;
    *(uint8_t*)0x7fff001fee94 = t800;
    *(uint8_t*)0x7fff001fee93 = t801;
    *(uint8_t*)0x7fff001fee92 = t802;
    *(uint8_t*)0x7fff001fee91 = t803;
    *(uint64_t*)0x7fff001fee90 = v8322;

    // 0x1421c9bdf: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fedf7 = t804;
    *(uint8_t*)0x7fff001fedf6 = t805;
    *(uint8_t*)0x7fff001fedf5 = t806;
    *(uint8_t*)0x7fff001fedf4 = t807;
    *(uint8_t*)0x7fff001fedf3 = t808;
    *(uint8_t*)0x7fff001fedf2 = t809;
    *(uint8_t*)0x7fff001fedf1 = t810;
    *(uint64_t*)0x7fff001fedf0 = v9250;

    // 0x1421c9bee: mov qword ptr [rbp - 0x30], r12
    *(uint8_t*)0x7fff001fee67 = t811;
    *(uint8_t*)0x7fff001fee66 = t812;
    *(uint8_t*)0x7fff001fee65 = t813;
    *(uint8_t*)0x7fff001fee64 = t814;
    *(uint8_t*)0x7fff001fee63 = t815;
    *(uint8_t*)0x7fff001fee62 = t816;
    *(uint8_t*)0x7fff001fee61 = t817;
    *(uint64_t*)0x7fff001fee60 = v9145;

    // 0x1421c9c09: mov edx, r15d
    *(bytes<0>*)<sym> = t818;

    // 0x1421c9c0c: and edx, ecx
    *(bytes<0>*)<sym> = t819;

    // 0x1421c9c0e: lea eax, [r15 + 0x60]
    *(bytes<0>*)<sym> = t820;

    // 0x1421c9c12: and eax, ecx
    *(bytes<0>*)<sym> = t821;

    // 0x1421c9c17: mov qword ptr [rbp - 0x98], r15
    *(uint8_t*)0x7fff001fedff = t822;
    *(uint8_t*)0x7fff001fedfe = t823;
    *(uint8_t*)0x7fff001fedfd = t824;
    *(uint8_t*)0x7fff001fedfc = t825;
    *(uint8_t*)0x7fff001fedfb = t826;
    *(uint8_t*)0x7fff001fedfa = t827;
    *(uint8_t*)0x7fff001fedf9 = t828;
    *(uint64_t*)0x7fff001fedf8 = v9280;

    // 0x1421c9c22: mov edi, esi
    *(bytes<0>*)<sym> = t829;

    // 0x1421c9c24: and edi, ecx
    *(bytes<0>*)<sym> = t830;

    // 0x1421c9c26: cmp eax, edx
    *(bytes<0>*)<sym> = t831;

    // 0x1421c9c28: adc esi, 0
    *(bytes<0>*)<sym> = t832;

    // 0x1421c9c2b: and ecx, esi
    *(bytes<0>*)<sym> = t833;

    // 0x1421c9c3b: cmp ecx, edi
    *(bytes<0>*)<sym> = t834;

    // 0x1421c9c3d: adc edx, 0
    *(bytes<0>*)<sym> = t835;

    // 0x1421c9c5f: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee7f = t836;
    *(uint8_t*)0x7fff001fee7e = t837;
    *(uint8_t*)0x7fff001fee7d = t838;
    *(uint8_t*)0x7fff001fee7c = t839;
    *(uint8_t*)0x7fff001fee7b = t840;
    *(uint8_t*)0x7fff001fee7a = t841;
    *(uint8_t*)0x7fff001fee79 = t842;
    *(uint64_t*)0x7fff001fee78 = v9422;

    // 0x1421c9c6f: cmp r15, rcx
    *(bytes<0>*)<sym> = t843;

    // 0x1421c9cc8: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee6f = t844;
    *(uint8_t*)0x7fff001fee6e = t845;
    *(uint8_t*)0x7fff001fee6d = t846;
    *(uint8_t*)0x7fff001fee6c = t847;
    *(uint8_t*)0x7fff001fee6b = t848;
    *(uint8_t*)0x7fff001fee6a = t849;
    *(uint8_t*)0x7fff001fee69 = t850;
    *(uint64_t*)0x7fff001fee68 = v9527;

    // 0x1421c9d4e: mov qword ptr [rbp - 0x90], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v9561;

    // 0x1421c9d9f: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee87 = t851;
    *(uint8_t*)0x7fff001fee86 = t852;
    *(uint8_t*)0x7fff001fee85 = t853;
    *(uint8_t*)0x7fff001fee84 = t854;
    *(uint8_t*)0x7fff001fee83 = t855;
    *(uint8_t*)0x7fff001fee82 = t856;
    *(uint8_t*)0x7fff001fee81 = t857;
    *(uint64_t*)0x7fff001fee80 = v9782;

    // 0x1421c9de5: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x7700640ee6659b15;

    // 0x1421c9e9d: mov edi, r15d
    *(bytes<0>*)<sym> = t858;

    // 0x1421c9ea0: and edi, eax
    *(bytes<0>*)<sym> = t859;

    // 0x1421c9ea2: mov qword ptr [rbp - 0x38], rdi
    *(uint8_t*)0x7fff001fee5f = t860;
    *(uint8_t*)0x7fff001fee5e = t861;
    *(uint8_t*)0x7fff001fee5d = t862;
    *(uint8_t*)0x7fff001fee5c = t863;
    *(uint8_t*)0x7fff001fee5b = t864;
    *(uint8_t*)0x7fff001fee5a = t865;
    *(uint8_t*)0x7fff001fee59 = t866;
    *(uint64_t*)0x7fff001fee58 = v10087;

    // 0x1421c9eb6: mov qword ptr [rbp - 0x48], r11
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v9896;

    // 0x1421c9ed8: mov qword ptr [rbp - 0x60], r13
    *(uint8_t*)0x7fff001fee37 = 0x0;
    *(uint8_t*)0x7fff001fee36 = 0x0;
    *(uint8_t*)0x7fff001fee35 = 0x0;
    *(uint8_t*)0x7fff001fee34 = 0x0;
    *(uint8_t*)0x7fff001fee33 = 0x0;
    *(uint8_t*)0x7fff001fee32 = 0x0;
    *(uint8_t*)0x7fff001fee31 = 0x0;
    *(uint64_t*)0x7fff001fee30 = v9263;

    // 0x1421c9f0a: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x945bc594975cbe6c;

    // 0x1421c9f1d: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee70 = v10241;

    // 0x1421c9f71: cmp r15, rax
    *(bytes<0>*)<sym> = t867;

    // 0x1421ca026: mov ebx, r15d
    *(bytes<0>*)<sym> = t858;

    // 0x1421ca031: mov qword ptr [rbp - 0x40], r10
    *(uint8_t*)0x7fff001fee57 = t868;
    *(uint8_t*)0x7fff001fee56 = t869;
    *(uint8_t*)0x7fff001fee55 = t870;
    *(uint8_t*)0x7fff001fee54 = t871;
    *(uint8_t*)0x7fff001fee53 = t872;
    *(uint8_t*)0x7fff001fee52 = t873;
    *(uint8_t*)0x7fff001fee51 = t874;
    *(uint64_t*)0x7fff001fee50 = v10562;

    // 0x1421ca042: movzx r10d, bl
    *(bytes<0>*)<sym> = t875;
    *(bytes<0>*)<sym> = t876;

    // 0x1421ca046: mov qword ptr [rbp - 8], r10
    *(uint8_t*)0x7fff001fee8f = t877;
    *(uint8_t*)0x7fff001fee8e = t878;
    *(uint8_t*)0x7fff001fee8d = t879;
    *(uint8_t*)0x7fff001fee8c = t880;
    *(uint8_t*)0x7fff001fee8b = t881;
    *(uint8_t*)0x7fff001fee8a = t882;
    *(uint8_t*)0x7fff001fee89 = t883;
    *(uint64_t*)0x7fff001fee88 = v10593;

    // 0x1421ca08f: cmp rbx, rax
    *(bytes<0>*)<sym> = t884;

    // 0x1421ca09a: movzx eax, dl
    *(bytes<0>*)<sym> = t885;
    *(bytes<0>*)<sym> = t886;

    // 0x1421ca09d: and ecx, eax
    *(bytes<0>*)<sym> = t887;

    // 0x1421ca0a2: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fee2f = t888;
    *(uint8_t*)0x7fff001fee2e = t889;
    *(uint8_t*)0x7fff001fee2d = t890;
    *(uint8_t*)0x7fff001fee2c = t891;
    *(uint8_t*)0x7fff001fee2b = t892;
    *(uint8_t*)0x7fff001fee2a = t893;
    *(uint8_t*)0x7fff001fee29 = t894;
    *(uint64_t*)0x7fff001fee28 = v10703;

    // 0x1421ca0d5: mov qword ptr [rbp - 0x80], r12
    *(uint8_t*)0x7fff001fee17 = t895;
    *(uint8_t*)0x7fff001fee16 = t896;
    *(uint8_t*)0x7fff001fee15 = t897;
    *(uint8_t*)0x7fff001fee14 = t898;
    *(uint8_t*)0x7fff001fee13 = t899;
    *(uint8_t*)0x7fff001fee12 = t900;
    *(uint8_t*)0x7fff001fee11 = t901;
    *(uint64_t*)0x7fff001fee10 = v10779;

    // 0x1421ca0e3: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fee27 = t902;
    *(uint8_t*)0x7fff001fee26 = t903;
    *(uint8_t*)0x7fff001fee25 = t904;
    *(uint8_t*)0x7fff001fee24 = t905;
    *(uint8_t*)0x7fff001fee23 = t906;
    *(uint8_t*)0x7fff001fee22 = t907;
    *(uint8_t*)0x7fff001fee21 = t908;
    *(uint64_t*)0x7fff001fee20 = v10606;

    // 0x1421ca0fb: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fee1f = t909;
    *(uint8_t*)0x7fff001fee1e = t910;
    *(uint8_t*)0x7fff001fee1d = t911;
    *(uint8_t*)0x7fff001fee1c = t912;
    *(uint8_t*)0x7fff001fee1b = t913;
    *(uint8_t*)0x7fff001fee1a = t914;
    *(uint8_t*)0x7fff001fee19 = t915;
    *(uint64_t*)0x7fff001fee18 = v10845;

    // 0x1421ca109: cmp r15, rax
    *(bytes<0>*)<sym> = t916;

    // 0x1421ca10f: mov qword ptr [rbp - 0x58], r15
    *(uint8_t*)0x7fff001fee3f = t917;
    *(uint8_t*)0x7fff001fee3e = t918;
    *(uint8_t*)0x7fff001fee3d = t919;
    *(uint8_t*)0x7fff001fee3c = t920;
    *(uint8_t*)0x7fff001fee3b = t921;
    *(uint8_t*)0x7fff001fee3a = t922;
    *(uint8_t*)0x7fff001fee39 = t923;
    *(uint64_t*)0x7fff001fee38 = v9404;

    // 0x1421ca14e: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x1;
    *(uint8_t*)0x7fff001fee0b = 0x40;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x3d;
    *(uint64_t*)0x7fff001fee08 = v10931;

    // 0x1421ca161: mov qword ptr [rbx + r10], rcx
    *(uint8_t*)0x7fff001fedef = t924;
    *(uint8_t*)0x7fff001fedee = t925;
    *(uint8_t*)0x7fff001feded = t926;
    *(uint8_t*)0x7fff001fedec = t927;
    *(uint8_t*)0x7fff001fedeb = t928;
    *(uint8_t*)0x7fff001fedea = t929;
    *(uint8_t*)0x7fff001fede9 = t930;
    *(uint64_t*)0x7fff001fede8 = v10944;

    // 0x1421ca169: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee6f = t931;
    *(uint8_t*)0x7fff001fee6e = t932;
    *(uint8_t*)0x7fff001fee6d = t933;
    *(uint8_t*)0x7fff001fee6c = t934;
    *(uint8_t*)0x7fff001fee6b = t935;
    *(uint8_t*)0x7fff001fee6a = t936;
    *(uint8_t*)0x7fff001fee69 = t937;
    *(uint64_t*)0x7fff001fee68 = v10961;

    // 0x1421ca203: mov ebx, eax
    *(bytes<0>*)<sym> = t938;

    // 0x1421ca208: movzx edi, bl
    *(bytes<0>*)<sym> = t939;
    *(bytes<0>*)<sym> = t940;

    // 0x1421ca20b: mov qword ptr [rbp - 0x18], rdi
    *(uint8_t*)0x7fff001fee7f = t941;
    *(uint8_t*)0x7fff001fee7e = t942;
    *(uint8_t*)0x7fff001fee7d = t943;
    *(uint8_t*)0x7fff001fee7c = t944;
    *(uint8_t*)0x7fff001fee7b = t945;
    *(uint8_t*)0x7fff001fee7a = t946;
    *(uint8_t*)0x7fff001fee79 = t947;
    *(uint64_t*)0x7fff001fee78 = v11153;

    // 0x1421ca213: mov qword ptr [rbp - 0x10], r12
    *(uint8_t*)0x7fff001fee87 = t948;
    *(uint8_t*)0x7fff001fee86 = t949;
    *(uint8_t*)0x7fff001fee85 = t950;
    *(uint8_t*)0x7fff001fee84 = t951;
    *(uint8_t*)0x7fff001fee83 = t952;
    *(uint8_t*)0x7fff001fee82 = t953;
    *(uint8_t*)0x7fff001fee81 = t954;
    *(uint64_t*)0x7fff001fee80 = v11166;

    // 0x1421ca25c: cmp r8, rcx
    *(bytes<0>*)<sym> = 0xe03fc45b8fcce9be;

    // 0x1421ca28f: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fee47 = t955;
    *(uint8_t*)0x7fff001fee46 = t956;
    *(uint8_t*)0x7fff001fee45 = t957;
    *(uint8_t*)0x7fff001fee44 = t958;
    *(uint8_t*)0x7fff001fee43 = t959;
    *(uint8_t*)0x7fff001fee42 = t960;
    *(uint8_t*)0x7fff001fee41 = t961;
    *(uint64_t*)0x7fff001fee40 = v11312;

    // 0x1421ca2a1: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fee5f = t962;
    *(uint8_t*)0x7fff001fee5e = t963;
    *(uint8_t*)0x7fff001fee5d = t964;
    *(uint8_t*)0x7fff001fee5c = t965;
    *(uint8_t*)0x7fff001fee5b = t864;
    *(uint8_t*)0x7fff001fee5a = t865;
    *(uint8_t*)0x7fff001fee59 = t866;
    *(uint64_t*)0x7fff001fee58 = v11338;

    // 0x1421ca2a8: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee8f = t966;
    *(uint8_t*)0x7fff001fee8e = t967;
    *(uint8_t*)0x7fff001fee8d = t968;
    *(uint8_t*)0x7fff001fee8c = t969;
    *(uint8_t*)0x7fff001fee8b = t970;
    *(uint8_t*)0x7fff001fee8a = t971;
    *(uint8_t*)0x7fff001fee89 = t972;
    *(uint64_t*)0x7fff001fee88 = v11329;

    // 0x1421ca2c4: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint64_t*)0x7fff001fee70 = v11384;

    // 0x1421ca3f9: mov qword ptr [r11], rbx
    *(uint8_t*)0x7fff001feeaf = t973;
    *(uint8_t*)0x7fff001feeae = t974;
    *(uint8_t*)0x7fff001feead = t975;
    *(uint8_t*)0x7fff001feeac = t976;
    *(uint8_t*)0x7fff001feeab = t977;
    *(uint8_t*)0x7fff001feeaa = t978;
    *(uint8_t*)0x7fff001feea9 = t979;
    *(uint64_t*)0x7fff001feea8 = v11642;

    // 0x1421ca3fc: mov qword ptr [r11 + 0xa8], r9
    *(uint8_t*)0x7fff001fef57 = t980;
    *(uint8_t*)0x7fff001fef56 = t981;
    *(uint8_t*)0x7fff001fef55 = t982;
    *(uint8_t*)0x7fff001fef54 = t983;
    *(uint8_t*)0x7fff001fef53 = t984;
    *(uint8_t*)0x7fff001fef52 = t985;
    *(uint8_t*)0x7fff001fef51 = t986;
    *(uint64_t*)0x7fff001fef50 = v11725;

    // 0x1421ca431: mov qword ptr [r11 + 0xf0], rdx
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint64_t*)0x7fff001fef98 = v11789;

    // 0x1421ca44e: mov qword ptr [r11 + 0x198], rax
    *(uint8_t*)0x7fff001ff047 = t987;
    *(uint8_t*)0x7fff001ff046 = t988;
    *(uint8_t*)0x7fff001ff045 = t989;
    *(uint8_t*)0x7fff001ff044 = t990;
    *(uint8_t*)0x7fff001ff043 = t991;
    *(uint8_t*)0x7fff001ff042 = t992;
    *(uint8_t*)0x7fff001ff041 = t993;
    *(uint64_t*)0x7fff001ff040 = v11834;

    // 0x1421ca476: mov qword ptr [r11 + 0x1a0], rax
    *(uint8_t*)0x7fff001ff04f = t994;
    *(uint8_t*)0x7fff001ff04e = t995;
    *(uint8_t*)0x7fff001ff04d = t996;
    *(uint8_t*)0x7fff001ff04c = t997;
    *(uint8_t*)0x7fff001ff04b = t998;
    *(uint8_t*)0x7fff001ff04a = t999;
    *(uint8_t*)0x7fff001ff049 = t1000;
    *(uint64_t*)0x7fff001ff048 = v11883;

    // 0x14038fd46: call 0x14038d18e
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x1;
    *(uint8_t*)0x7fff001feea3 = 0x40;
    *(uint8_t*)0x7fff001feea2 = 0x38;
    *(uint8_t*)0x7fff001feea1 = 0xfd;
    *(uint64_t*)0x7fff001feea0 = 0x14038fd4b;
```
