# Devirtualized pseudocode — chain driver_1404728b2

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1404728b2` |
| seed | `0x4671ae8200cd6d07` |
| insns_emulated | `4000` |
| expected_insns | `2211` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xc7ac146427048537` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 2126 |
| raw mem_writes | 5286 |
| stmts after lifting | 4150 |
| constant-only writes before fold | 2218 |
| constant-only writes after fold  | 2218 |
| byte-stores coalesced | 197 |
| stmts killed by DCE | 1625 |
| CSE duplicate RHS avoided | 59 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.33 |

## Final register state (meta.final_regs)

```
   rax = 0xc7ac146427047829
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x0
   rsp = 0x7fff001feed8
   rip = 0xc7ac146427048539
```

## CSE common sub-expressions

```
    t1 = (v3449 & v3432)
    t2 = (v3634 + v3634)
    t3 = (v3632 + v3432)
    t4 = (v3649 - v3641)
    t5 = (v3674 >> 0x21)
    t6 = (v3432 >> 0x21)
    t7 = zext<?>(v3690)
    t8 = (v3714 & v3712)
    t9 = (v3664 & v3712)
   t10 = (v3741 >> 0x22)
   t11 = (v3750 >> 0x22)
   t12 = zext<?>(v3778)
   t13 = (v3666 & v3712)
   t14 = zext<?>(v3802)
   t15 = (v3803 << 0x22)
   t16 = (v3811 | v3787)
   t17 = (v3632 - v3818)
   t18 = (v4650 ^ v4646)
   t19 = (v4652 * v4646)
   t20 = (v4663 >> 0x3c)
   t21 = (v4672 >> 0x20)
   t22 = (v4674 >> (zext<64>(extract<7:0>(v4665)) & 0x3f))
   t23 = (v4681 ^ v4659)
   t24 = (v4697 ^ v4695)
   t25 = (v4699 * v4695)
   t26 = (v4710 >> 0x3c)
   t27 = (v4719 >> 0x20)
   t28 = (v4721 >> (zext<64>(extract<7:0>(v4712)) & 0x3f))
   t29 = (v4688 * v4646)
   t30 = (v4728 ^ v4706)
   t31 = (v4739 * v4695)
   t32 = (v4735 ^ v4746)
   t33 = (v4780 ^ v4778)
   t34 = (v4782 * v4778)
   t35 = (v4793 >> 0x3c)
   t36 = (v4802 >> 0x20)
   t37 = (v4804 >> (zext<64>(extract<7:0>(v4795)) & 0x3f))
   t38 = (v4820 + v4771)
   t39 = (v4811 ^ v4789)
   t40 = (v4847 * v4778)
   t41 = (v4854 ^ v4746)
   t42 = (v4865 ^ v4858)
   t43 = (v4876 ^ v4874)
   t44 = (v4878 * v4874)
   t45 = (v4889 >> 0x3c)
   t46 = (v4898 >> 0x20)
   t47 = (v4900 >> (zext<64>(extract<7:0>(v4891)) & 0x3f))
   t48 = (v4907 ^ v4885)
   t49 = (v4914 * v4874)
   t50 = (v4921 ^ v4746)
   t51 = (v4932 ^ v4925)
   t52 = (v4934 | v4867)
   t53 = concat(0x0, ((v5035 == 1) ? 0x1 : 0x0))
   t54 = (v4648 ^ v5041)
   t55 = (v5043 * v5041)
   t56 = (v5054 >> 0x3c)
   t57 = (v5063 >> 0x20)
   t58 = (v5065 >> (zext<64>(extract<7:0>(v5056)) & 0x3f))
   t59 = (v5072 ^ v5050)
   t60 = (v5088 * v5041)
   t61 = (v5095 ^ v4746)
   t62 = concat(0x0, ((v5121 == 1) ? 0x1 : 0x0))
   t63 = zext<?>(v5169)
   t64 = (v5361 * v5177)
   t65 = -(v5363)
   t66 = (v5408 + v5400)
   t67 = (v5400 + v5614)
   t68 = (v5632 - v5418)
   t69 = (v5642 + v5634)
   t70 = (v5400 + v5723)
   t71 = (v5745 - v5418)
   t72 = (v5763 + v5755)
   t73 = (v5790 - v5777)
   t74 = (v5792 - v5773)
   t75 = (v5808 + v5800)
   t76 = (v5400 + v6210)
   t77 = (v6228 - v5418)
   t78 = (v6244 - v5773)
   t79 = (v6268 + v6260)
   t80 = (v6280 + v5363)
   t81 = (v6288 + v5777)
   t82 = (v6296 + v5773)
   t83 = (v6322 + v6320)
   t84 = zext<?>(v6359)
   t85 = zext<?>(v6362)
   t86 = zext<?>(v6370)
   t87 = zext<?>(v6379)
   t88 = zext<?>(v6384)
   t89 = zext<?>(v6392)
   t90 = zext<?>(v6401)
   t91 = zext<?>(v6404)
   t92 = zext<?>(v6413)
   t93 = (v6421 >> 0x15)
   t94 = (v6430 >> 0x14)
   t95 = zext<?>(v6439)
   t96 = concat(0x0, ((v6456 == 1) ? 0x1 : 0x0))
   t97 = concat(0x0, (((~(v6473) & ~(v6477)) == 1) ? 0x1 : 0x0))
   t98 = zext<?>(v6481)
   t99 = zext<?>(v6499)
  t100 = zext<?>(v6504)
  t101 = zext<?>(v6513)
  t102 = (v6514 << 0x15)
  t103 = (v6414 | v6524)
  t104 = zext<?>(v6538)
  t105 = zext<?>(v6546)
  t106 = (v6554 >> 0x2a)
  t107 = (v6563 >> 0x29)
  t108 = zext<?>(v6572)
  t109 = concat(0x0, ((v6589 == 1) ? 0x1 : 0x0))
  t110 = concat(0x0, ((v6609 == 1) ? 0x1 : 0x0))
  t111 = zext<?>(v6613)
  t112 = zext<?>(v6616)
  t113 = zext<?>(v6624)
  t114 = concat(0x0, (((~(v6641) & ~(v6645)) == 1) ? 0x1 : 0x0))
  t115 = zext<?>(v6649)
  t116 = zext<?>(v6657)
  t117 = concat(0x0, ((v6678 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v6682)
  t119 = (v6691 & v6531)
  t120 = zext<?>(v6700)
  t121 = zext<?>(v6703)
  t122 = zext<?>(v6711)
  t123 = zext<?>(v6721)
  t124 = zext<?>(v6726)
  t125 = zext<?>(v6734)
  t126 = zext<?>(v6743)
  t127 = zext<?>(v6752)
  t128 = (v6744 << 0x2a)
  t129 = (v6693 | v6760)
  t130 = (v6774 >> 0x3f)
  t131 = (v6357 >> 0x3e)
  t132 = zext<?>(v6790)
  t133 = concat(0x0, (((v6609 == 1) ? 0x1 : 0x0) & v6494))
  t134 = concat(0x0, (((v6589 == 1) ? 0x1 : 0x0) | (((v6609 == 1) ? 0x1 : 0x0) & v6494)))
  t135 = concat(extract<63:8>(v6776), ((v6817 == 1) ? 0x1 : 0x0))
  t136 = concat(extract<63:8>(v6776), (((v6817 == 1) ? 0x1 : 0x0) & (((v6589 == 1) ? 0x1 : 0x0) | (((v6609 == 1) ? 0x1 : 0x0) & v6494))))
  t137 = concat(extract<63:8>(v6683), ((v6830 == 1) ? 0x1 : 0x0))
  t138 = concat(extract<63:8>(v6683), (((v6830 == 1) ? 0x1 : 0x0) | (((v6817 == 1) ? 0x1 : 0x0) & (((v6589 == 1) ? 0x1 : 0x0) | (((v6609 == 1) ? 0x1 : 0x0) & v6494)))))
  t139 = concat(extract<63:8>(v6683), ((((v6830 == 1) ? 0x1 : 0x0) | (((v6817 == 1) ? 0x1 : 0x0) & (((v6589 == 1) ? 0x1 : 0x0) | (((v6609 == 1) ? 0x1 : 0x0) & v6494)))) ^ extract<7:0>(v6790)))
  t140 = concat(0x0, (((v6678 == 1) ? 0x1 : 0x0) & (((~(v6473) & ~(v6477)) == 1) ? 0x1 : 0x0)))
  t141 = concat(0x0, ((((~(v6641) & ~(v6645)) == 1) ? 0x1 : 0x0) | (((v6678 == 1) ? 0x1 : 0x0) & (((~(v6473) & ~(v6477)) == 1) ? 0x1 : 0x0))))
  t142 = zext<?>(v6866)
  t143 = zext<?>(v6875)
  t144 = concat(extract<63:8>(v6776), ((v6889 == 1) ? 0x1 : 0x0))
  t145 = concat(extract<63:8>(v6776), (((v6889 == 1) ? 0x1 : 0x0) & ((((~(v6641) & ~(v6645)) == 1) ? 0x1 : 0x0) | (((v6678 == 1) ? 0x1 : 0x0) & (((~(v6473) & ~(v6477)) == 1) ? 0x1 : 0x0)))))
  t146 = concat(0x0, (((~(v6902) & ~(v6906)) == 1) ? 0x1 : 0x0))
  t147 = concat(0x0, ((((~(v6902) & ~(v6906)) == 1) ? 0x1 : 0x0) | (((v6889 == 1) ? 0x1 : 0x0) & ((((~(v6641) & ~(v6645)) == 1) ? 0x1 : 0x0) | (((v6678 == 1) ? 0x1 : 0x0) & (((~(v6473) & ~(v6477)) == 1) ? 0x1 : 0x0))))))
  t148 = concat(0x0, (((((~(v6902) & ~(v6906)) == 1) ? 0x1 : 0x0) | (((v6889 == 1) ? 0x1 : 0x0) & ((((~(v6641) & ~(v6645)) == 1) ? 0x1 : 0x0) | (((v6678 == 1) ? 0x1 : 0x0) & (((~(v6473) & ~(v6477)) == 1) ? 0x1 : 0x0))))) ^ ((((v6830 == 1) ? 0x1 : 0x0) | (((v6817 == 1) ? 0x1 : 0x0) & (((v6589 == 1) ? 0x1 : 0x0) | (((v6609 == 1) ? 0x1 : 0x0) & v6494)))) ^ extract<7:0>(v6790))))
  t149 = zext<?>(v6925)
  t150 = (v6926 << 0x3f)
  t151 = ((extract<0:0>((v6767 >> 0x3f)) == 0) ? v6767 : (v6767 & (v6767 - 0x8000000000000000)))
  t152 = (v6936 | v6928)
  t153 = (v6958 - v6938)
  t154 = (v6968 * v6951)
  t155 = -(v6938)
  t156 = (v6976 - v6970)
  t157 = (v6960 - v6970)
  t158 = (v6970 + v6938)
  t159 = (v7000 + v7012)
  t160 = (v6992 - v7012)
  t161 = (v6984 - v7012)
  t162 = (v7016 + v7051)
  t163 = (v7032 - v7051)
  t164 = (v7024 - v7051)
  t165 = (v7130 * v7132)
  t166 = (v7147 | v6945)
  t167 = (v7167 * v7132)
  t168 = (v7175 * v7173)
  t169 = (v7177 + v7134)
  t170 = (v7169 * v7128)
  t171 = (v7214 * v7132)
  t172 = (v7132 * v7173)
  t173 = (v7216 + v2792)
  t174 = (v7224 + v7189)
  t175 = (v7206 + v7232)
  t176 = (v7189 - v7248)
  t177 = (v7252 + v7220)
  t178 = (v7270 + v7232)
  t179 = (v7181 + v7248)
  t180 = (v7277 - v7248)
  t181 = (v7293 - v7303)
  t182 = (v7315 + v7307)
  t183 = (v7285 + v7303)
  t184 = (v7260 - v7303)
  t185 = (v7384 - v7377)
  t186 = (v7394 + v7386)
  t187 = concat(extract<63:8>(v7435), 0x1)
  t188 = concat(extract<63:8>(v7435), 0x0)
  t189 = (v7512 - v7499)
  t190 = (v7528 + v7520)
  t191 = (v7396 - v7499)
  t192 = (v7499 + v7377)
  t193 = (v7574 + v7566)
  t194 = (v7704 * v7706)
  t195 = (v7706 - v7712)
  t196 = (v7708 - v7712)
  t197 = (v7739 - v7735)
  t198 = (v7755 + v7735)
  t199 = (v7712 + v7759)
  t200 = -(v7759)
  t201 = (v7817 | v7726)
  t202 = (v7824 | v7488)
  t203 = (v7845 - v6938)
  t204 = (v7847 * v7838)
  t205 = (v7855 + v6938)
  t206 = (v7884 | v7726)
  t207 = (v7891 | v7488)
  t208 = (v7907 * v3374)
  t209 = (v7946 - v7939)
  t210 = (v7956 + v7948)
  t211 = (v6951 * v7958)
  t212 = (v7939 + v7966)
  t213 = (v7978 - v7970)
  t214 = (v7988 + v7980)
  t215 = (v7966 + v7998)
  t216 = (v7958 - v8002)
  t217 = (v8024 - v7970)
  t218 = (v8026 - v7998)
  t219 = (v8034 - v8020)
  t220 = (v8052 + v8050)
  t221 = (v7998 + v7970)
  t222 = (v8010 - v8020)
  t223 = (v8062 + v8020)
  t224 = (v8106 + v8098)
  t225 = (v8282 * v5170)
  t226 = -(v8290)
  t227 = (v8302 + v8294)
  t228 = (v8294 - v8312)
  t229 = (v8324 + v8316)
  t230 = (v8346 + v8338)
  t231 = (v8338 - v8356)
  t232 = (v8368 + v8360)
  t233 = (v8392 + v8390)
  t234 = (v8408 + v8290)
  t235 = (v8416 + v8312)
  t236 = (v8432 + v8356)
  t237 = (v8456 + v6336)
  t238 = (v8472 + v8464)
  t239 = (v9076 * v8862)
  t240 = (v9093 * v8862)
  t241 = zext<?>(v9940)
  t242 = zext<?>(v9949)
  t243 = zext<?>(v9964)
  t244 = zext<?>(v9973)
  t245 = zext<?>(v9982)
  t246 = (v12002 ^ v12004)
  t247 = (v12006 * v12004)
  t248 = (v12017 >> 0x3c)
  t249 = (v12026 >> 0x20)
  t250 = (v12028 >> (zext<64>(extract<7:0>(v12019)) & 0x3f))
  t251 = (v12035 ^ v12013)
  t252 = (v12052 * v12004)
  t253 = (v12065 ^ v12063)
  t254 = (v12067 * v12063)
  t255 = (v12078 >> 0x3c)
  t256 = (v12087 >> 0x20)
  t257 = (v12089 >> (zext<64>(extract<7:0>(v12080)) & 0x3f))
  t258 = (v12096 ^ v12074)
  t259 = (v12103 * v12063)
  t260 = (v12110 ^ v12059)
  t261 = (v12123 ^ v12121)
  t262 = (v12125 * v12121)
  t263 = (v12136 >> 0x3c)
  t264 = (v12145 >> 0x20)
  t265 = (v12147 >> (zext<64>(extract<7:0>(v12138)) & 0x3f))
  t266 = (v12161 ^ v12114)
  t267 = (v12154 ^ v12132)
  t268 = (v12170 * v12121)
  t269 = (v12177 ^ v12059)
  t270 = (v12188 ^ v12181)
  t271 = (v12190 | v12163)
  t272 = (v12206 ^ v12204)
  t273 = (v12208 * v12204)
  t274 = (v12219 >> 0x3c)
  t275 = (v12228 >> 0x20)
  t276 = (v12230 >> (zext<64>(extract<7:0>(v12221)) & 0x3f))
  t277 = (v12237 ^ v12215)
  t278 = (v12244 * v12204)
  t279 = (v12251 ^ v12059)
  t280 = (v12262 ^ v12255)
  t281 = (v12264 | v12197)
  t282 = concat(0x0, ((v12335 == 1) ? 0x1 : 0x0))
  t283 = (v12000 ^ v12339)
  t284 = (v12341 * v12339)
  t285 = (v12352 >> 0x3c)
  t286 = (v12361 >> 0x20)
  t287 = (v12363 >> (zext<64>(extract<7:0>(v12354)) & 0x3f))
  t288 = (v12370 ^ v12348)
  t289 = (v12401 * v12339)
  t290 = (v12408 ^ v12059)
  t291 = (v12412 - v11540)
  t292 = (v12430 - v11655)
  t293 = (v12462 + v12454)
  t294 = (v12288 + v8517)
  t295 = (v12488 + v12480)
  t296 = (v12525 - v12565)
  t297 = (v12573 + v12593)
  t298 = (v12565 + v12593)
  t299 = (v12581 - v12593)
  t300 = -(v12605)
  t301 = (v12597 + v12633)
  t302 = (v12613 - v12633)
  t303 = (v12621 - v12633)
  t304 = (v12749 * v12751)
  t305 = (v12751 - v12759)
  t306 = (v12761 + v12776)
  t307 = (v12742 + v12780)
  t308 = (v12753 - v12784)
  t309 = (v12792 - v12757)
  t310 = (v12800 + v12776)
  t311 = (v12824 - v12784)
  t312 = (v12831 - v12816)
  t313 = (v12847 + v12839)
  t314 = (v12761 - v12780)
  t315 = (v12857 - v12816)
  t316 = (v12865 - v12873)
  t317 = (v12877 + v12776)
  t318 = (v12895 - v12784)
  t319 = (v12902 - v12816)
  t320 = (v12916 - v12873)
  t321 = (v12940 + v12932)
  t322 = (v12780 + v12759)
  t323 = (v12950 + v12816)
  t324 = (v12958 + v12873)
  t325 = (v13012 + v13004)
  t326 = (v13229 - v13222)
  t327 = (v13239 + v13231)
  t328 = (v13222 + v13258)
  t329 = (v13264 - v13271)
  t330 = (v13287 + v13279)
  t331 = (v13258 + v13299)
  t332 = (v13241 - v13303)
  t333 = (v13329 - v13271)
  t334 = (v13336 - v13299)
  t335 = (v13360 + v13352)
  t336 = (v13299 + v13271)
  t337 = (v13416 + v13408)
  t338 = (v13609 - v13611)
  t339 = (v13613 + v13621)
  t340 = (v13631 - v13739)
  t341 = (v13778 - v13764)
  t342 = (v13764 + v13796)
  t343 = (v13752 - v13811)
  t344 = (v13956 * v13952)
  t345 = (v13962 * v13952)
  t346 = (v13958 + v13950)
  t347 = (v13978 - v13976)
  t348 = (v13988 + v13980)
  t349 = (v13990 + v13964)
  t350 = (v13968 + v14006)
  t351 = (v13964 - v14006)
  t352 = (v14061 - v13764)
  t353 = (v14069 - v13796)
  t354 = (v14087 + v13811)
  t355 = (v14178 + v14176)
  t356 = (v14196 - v14188)
  t357 = (v14208 + v14206)
  t358 = (v14241 + v14176)
  t359 = (v14243 + v12412)
  t360 = (v14372 + v12502)
  t361 = (v14623 * v14621)
  t362 = (v14629 >> 0x20)
  t363 = (v14638 >> 0x3c)
  t364 = (v14631 >> (zext<64>(extract<7:0>(v14640)) & 0x3f))
  t365 = (v14647 ^ v14625)
  t366 = (v14654 * v14621)
  t367 = (v14661 ^ v14615)
  t368 = (v14672 * v14665)
  t369 = (v14678 ^ v14674)
  t370 = (v14680 * v14613)
  t371 = (v14691 * v14665)
  t372 = -(v14693)
  t373 = (v14709 * v14665)
  t374 = -(v14711)
  t375 = (v14727 * v14665)
  t376 = (v14733 ^ v14615)
  t377 = (v14735 ^ v14729)
  t378 = (v14617 * v14665)
  t379 = (v14769 - v14765)
  t380 = extract<63:56>(v2048)
  t381 = extract<55:48>(v2048)
  t382 = extract<47:40>(v2048)
  t383 = extract<39:32>(v2048)
  t384 = extract<31:24>(v2048)
  t385 = extract<23:16>(v2048)
  t386 = extract<15:8>(v2048)
  t387 = extract<63:56>(v2050)
  t388 = extract<55:48>(v2050)
  t389 = extract<47:40>(v2050)
  t390 = extract<39:32>(v2050)
  t391 = extract<31:24>(v2050)
  t392 = extract<23:16>(v2050)
  t393 = extract<15:8>(v2050)
  t394 = extract<63:56>(v2054)
  t395 = extract<55:48>(v2054)
  t396 = extract<47:40>(v2054)
  t397 = extract<39:32>(v2054)
  t398 = extract<31:24>(v2054)
  t399 = extract<23:16>(v2054)
  t400 = extract<15:8>(v2054)
  t401 = extract<63:56>(v2058)
  t402 = extract<55:48>(v2058)
  t403 = extract<47:40>(v2058)
  t404 = extract<39:32>(v2058)
  t405 = extract<31:24>(v2058)
  t406 = extract<23:16>(v2058)
  t407 = extract<15:8>(v2058)
  t408 = extract<63:56>(v2056)
  t409 = extract<55:48>(v2056)
  t410 = extract<47:40>(v2056)
  t411 = extract<39:32>(v2056)
  t412 = extract<31:24>(v2056)
  t413 = extract<23:16>(v2056)
  t414 = extract<15:8>(v2056)
  t415 = extract<63:56>(v2051)
  t416 = extract<55:48>(v2051)
  t417 = extract<47:40>(v2051)
  t418 = extract<39:32>(v2051)
  t419 = extract<31:24>(v2051)
  t420 = extract<23:16>(v2051)
  t421 = extract<15:8>(v2051)
  t422 = extract<63:56>(v2053)
  t423 = extract<55:48>(v2053)
  t424 = extract<47:40>(v2053)
  t425 = extract<39:32>(v2053)
  t426 = extract<31:24>(v2053)
  t427 = extract<23:16>(v2053)
  t428 = extract<15:8>(v2053)
  t429 = extract<63:56>(v2055)
  t430 = extract<55:48>(v2055)
  t431 = extract<47:40>(v2055)
  t432 = extract<39:32>(v2055)
  t433 = extract<31:24>(v2055)
  t434 = extract<23:16>(v2055)
  t435 = extract<15:8>(v2055)
  t436 = extract<63:56>(v2057)
  t437 = extract<55:48>(v2057)
  t438 = extract<47:40>(v2057)
  t439 = extract<39:32>(v2057)
  t440 = extract<31:24>(v2057)
  t441 = extract<23:16>(v2057)
  t442 = extract<15:8>(v2057)
  t443 = extract<63:56>(v2403)
  t444 = extract<55:48>(v2403)
  t445 = extract<47:40>(v2403)
  t446 = extract<39:32>(v2403)
  t447 = extract<31:24>(v2403)
  t448 = extract<23:16>(v2403)
  t449 = extract<15:8>(v2403)
  t450 = extract<63:56>(v2059)
  t451 = extract<55:48>(v2059)
  t452 = extract<47:40>(v2059)
  t453 = extract<39:32>(v2059)
  t454 = extract<31:24>(v2059)
  t455 = extract<23:16>(v2059)
  t456 = extract<15:8>(v2059)
  t457 = extract<63:56>(v2049)
  t458 = extract<55:48>(v2049)
  t459 = extract<47:40>(v2049)
  t460 = extract<39:32>(v2049)
  t461 = extract<31:24>(v2049)
  t462 = extract<23:16>(v2049)
  t463 = extract<15:8>(v2049)
  t464 = extract<63:56>(v3374)
  t465 = extract<55:48>(v3374)
  t466 = extract<47:40>(v3374)
  t467 = extract<39:32>(v3374)
  t468 = extract<31:24>(v3374)
  t469 = extract<23:16>(v3374)
  t470 = extract<15:8>(v3374)
  t471 = extract<63:56>(v3406)
  t472 = extract<55:48>(v3406)
  t473 = extract<47:40>(v3406)
  t474 = extract<39:32>(v3406)
  t475 = extract<31:24>(v3406)
  t476 = extract<23:16>(v3406)
  t477 = extract<15:8>(v3406)
  t478 = extract<63:56>(v3419)
  t479 = extract<55:48>(v3419)
  t480 = extract<47:40>(v3419)
  t481 = extract<39:32>(v3419)
  t482 = extract<31:24>(v3419)
  t483 = extract<23:16>(v3419)
  t484 = extract<15:8>(v3419)
  t485 = extract<63:56>(v3436)
  t486 = extract<55:48>(v3436)
  t487 = extract<47:40>(v3436)
  t488 = extract<39:32>(v3436)
  t489 = extract<31:24>(v3436)
  t490 = extract<23:16>(v3436)
  t491 = extract<15:8>(v3436)
  t492 = extract<63:56>(v3451)
  t493 = extract<55:48>(v3451)
  t494 = extract<47:40>(v3451)
  t495 = extract<39:32>(v3451)
  t496 = extract<31:24>(v3451)
  t497 = extract<23:16>(v3451)
  t498 = extract<15:8>(v3451)
  t499 = extract<63:56>(v3464)
  t500 = extract<55:48>(v3464)
  t501 = extract<47:40>(v3464)
  t502 = extract<39:32>(v3464)
  t503 = extract<31:24>(v3464)
  t504 = extract<23:16>(v3464)
  t505 = extract<15:8>(v3464)
  t506 = extract<63:56>(v3432)
  t507 = extract<55:48>(v3432)
  t508 = extract<47:40>(v3432)
  t509 = extract<39:32>(v3432)
  t510 = extract<31:24>(v3432)
  t511 = extract<23:16>(v3432)
  t512 = extract<15:8>(v3432)
  t513 = (extract<31:0>(v3676) & extract<31:0>(v3683))
  t514 = extract<63:56>(v3632)
  t515 = extract<55:48>(v3632)
  t516 = extract<47:40>(v3632)
  t517 = extract<39:32>(v3632)
  t518 = extract<31:24>(v3632)
  t519 = extract<23:16>(v3632)
  t520 = extract<15:8>(v3632)
  t521 = (v3723 - v3716)
  t522 = ((extract<31:0>(v3763) + extract<31:0>(v3743)) + zext<?>(v3772))
  t523 = (v3723 - v3787)
  t524 = (v3778 - (v3690 + zext<?>(v3796)))
  t525 = extract<63:56>(v3818)
  t526 = extract<55:48>(v3818)
  t527 = extract<47:40>(v3818)
  t528 = extract<39:32>(v3818)
  t529 = extract<31:24>(v3818)
  t530 = extract<23:16>(v3818)
  t531 = extract<15:8>(v3818)
  t532 = extract<63:56>(v3850)
  t533 = extract<55:48>(v3850)
  t534 = extract<47:40>(v3850)
  t535 = extract<39:32>(v3850)
  t536 = extract<31:24>(v3850)
  t537 = extract<23:16>(v3850)
  t538 = extract<15:8>(v3850)
  t539 = extract<63:56>(v4828)
  t540 = extract<55:48>(v4828)
  t541 = extract<47:40>(v4828)
  t542 = extract<39:32>(v4828)
  t543 = extract<31:24>(v4828)
  t544 = extract<23:16>(v4828)
  t545 = extract<15:8>(v4828)
  t546 = (v5099 - v5106)
  t547 = (extract<31:0>(v5125) & extract<31:0>(v5039))
  t548 = extract<63:56>(v5170)
  t549 = extract<55:48>(v5170)
  t550 = extract<47:40>(v5170)
  t551 = extract<39:32>(v5170)
  t552 = extract<31:24>(v5169)
  t553 = extract<23:16>(v5169)
  t554 = extract<15:8>(v5169)
  t555 = extract<63:56>(v5363)
  t556 = extract<55:48>(v5363)
  t557 = extract<47:40>(v5363)
  t558 = extract<39:32>(v5363)
  t559 = extract<31:24>(v5363)
  t560 = extract<23:16>(v5363)
  t561 = extract<15:8>(v5363)
  t562 = extract<63:56>(v5777)
  t563 = extract<55:48>(v5777)
  t564 = extract<47:40>(v5777)
  t565 = extract<39:32>(v5777)
  t566 = extract<31:24>(v5777)
  t567 = extract<23:16>(v5777)
  t568 = extract<15:8>(v5777)
  t569 = extract<63:56>(v6336)
  t570 = extract<55:48>(v6336)
  t571 = extract<47:40>(v6336)
  t572 = extract<39:32>(v6336)
  t573 = extract<31:24>(v6336)
  t574 = extract<23:16>(v6336)
  t575 = extract<15:8>(v6336)
  t576 = extract<31:0>(v6357)
  t577 = (v6359 & 0xcfac7)
  t578 = (v6362 + v6362)
  t579 = extract<31:0>((v6357 + v6355))
  t580 = (v6379 & 0x1fffff)
  t581 = -(v6370)
  t582 = extract<31:0>((v6357 + v6393))
  t583 = (v6401 + 0xcfac7)
  t584 = (v6404 & 0x1fffff)
  t585 = (extract<31:0>(v6432) & 0x10d91e)
  t586 = (v6384 - 0xcfac7)
  t587 = (v6413 - v6384)
  t588 = (extract<31:0>(v6423) + extract<31:0>(v6462))
  t589 = extract<31:0>(v6462)
  t590 = extract<31:0>((v6482 + v6497))
  t591 = (v6499 - v6439)
  t592 = (v6504 - extract<31:0>(v6479))
  t593 = (v6499 & 0x1fffff)
  t594 = (v6513 & 0x1fffff)
  t595 = (extract<31:0>(v6565) & 0x1dd8cb)
  t596 = (v6538 - 0x186c8f)
  t597 = (v6481 & 0x1fffff)
  t598 = extract<31:0>(v6611)
  t599 = (v6613 & extract<31:0>(v6462))
  t600 = (v6616 | extract<31:0>(v6595))
  t601 = (v6546 - v6538)
  t602 = (v6439 | extract<31:0>(v6479))
  t603 = -(v6649)
  t604 = (v6657 & 0x1fffff)
  t605 = (v6624 + extract<31:0>(v6556))
  t606 = extract<31:0>(v6680)
  t607 = (v6700 & extract<31:0>(v6479))
  t608 = (v6703 | extract<31:0>(v6647))
  t609 = extract<31:0>((v6683 + v6719))
  t610 = (v6721 & 0x1fffff)
  t611 = (v6721 - v6572)
  t612 = (v6734 - v6711)
  t613 = (0x1fffff & v6743)
  t614 = (extract<31:0>(v6783) ^ extract<31:0>(v6776))
  t615 = (v6682 & 0x1fffff)
  t616 = (v6726 - 0x1eec65)
  t617 = (v6711 + v6572)
  t618 = -(v6866)
  t619 = (v6875 & 0x1fffff)
  t620 = (v6752 - v6726)
  t621 = (((((~(v6902) & ~(v6906)) == 1) ? 0x1 : 0x0) | (((v6889 == 1) ? 0x1 : 0x0) & ((((~(v6641) & ~(v6645)) == 1) ? 0x1 : 0x0) | (((v6678 == 1) ? 0x1 : 0x0) & (((~(v6473) & ~(v6477)) == 1) ? 0x1 : 0x0))))) ^ ((((v6830 == 1) ? 0x1 : 0x0) | (((v6817 == 1) ? 0x1 : 0x0) & (((v6589 == 1) ? 0x1 : 0x0) | (((v6609 == 1) ? 0x1 : 0x0) & v6494)))) ^ extract<7:0>(v6790)))
  t622 = zext<?>(v6924)
  t623 = extract<63:56>(v7149)
  t624 = extract<55:48>(v7149)
  t625 = extract<47:40>(v7149)
  t626 = extract<39:32>(v7149)
  t627 = extract<31:24>(v7149)
  t628 = extract<23:16>(v7149)
  t629 = extract<15:8>(v7149)
  t630 = extract<63:56>(v7435)
  t631 = extract<55:48>(v7435)
  t632 = extract<47:40>(v7435)
  t633 = extract<39:32>(v7435)
  t634 = extract<31:24>(v7435)
  t635 = extract<23:16>(v7435)
  t636 = extract<15:8>(v7435)
  t637 = extract<63:56>(v7120)
  t638 = extract<55:48>(v7120)
  t639 = extract<47:40>(v7120)
  t640 = extract<39:32>(v7120)
  t641 = extract<31:24>(v7120)
  t642 = extract<23:16>(v7120)
  t643 = extract<15:8>(v7120)
  t644 = extract<63:56>(v7367)
  t645 = extract<55:48>(v7367)
  t646 = extract<47:40>(v7367)
  t647 = extract<39:32>(v7367)
  t648 = extract<31:24>(v7367)
  t649 = extract<23:16>(v7367)
  t650 = extract<15:8>(v7367)
  t651 = extract<63:56>(v7588)
  t652 = extract<55:48>(v7588)
  t653 = extract<47:40>(v7588)
  t654 = extract<39:32>(v7588)
  t655 = extract<31:24>(v7588)
  t656 = extract<23:16>(v7588)
  t657 = extract<15:8>(v7588)
  t658 = extract<63:56>(v7796)
  t659 = extract<55:48>(v7796)
  t660 = extract<47:40>(v7796)
  t661 = extract<39:32>(v7796)
  t662 = extract<31:24>(v7796)
  t663 = extract<23:16>(v7796)
  t664 = extract<15:8>(v7796)
  t665 = extract<63:56>(v7859)
  t666 = extract<55:48>(v7859)
  t667 = extract<47:40>(v7859)
  t668 = extract<39:32>(v7859)
  t669 = extract<31:24>(v7859)
  t670 = extract<23:16>(v7859)
  t671 = extract<15:8>(v7859)
  t672 = extract<63:56>(v7918)
  t673 = extract<55:48>(v7918)
  t674 = extract<47:40>(v7918)
  t675 = extract<39:32>(v7918)
  t676 = extract<31:24>(v7918)
  t677 = extract<23:16>(v7918)
  t678 = extract<15:8>(v7918)
  t679 = extract<63:56>(v8120)
  t680 = extract<55:48>(v8120)
  t681 = extract<47:40>(v8120)
  t682 = extract<39:32>(v8120)
  t683 = extract<31:24>(v8120)
  t684 = extract<23:16>(v8120)
  t685 = extract<15:8>(v8120)
  t686 = extract<63:56>(v8490)
  t687 = extract<55:48>(v8490)
  t688 = extract<47:40>(v8490)
  t689 = extract<39:32>(v8490)
  t690 = extract<31:24>(v8490)
  t691 = extract<23:16>(v8490)
  t692 = extract<15:8>(v8490)
  t693 = extract<63:56>(v8517)
  t694 = extract<55:48>(v8517)
  t695 = extract<47:40>(v8517)
  t696 = extract<39:32>(v8517)
  t697 = extract<31:24>(v8517)
  t698 = extract<23:16>(v8517)
  t699 = extract<15:8>(v8517)
  t700 = extract<63:56>(v8743)
  t701 = extract<55:48>(v8743)
  t702 = extract<47:40>(v8743)
  t703 = extract<39:32>(v8743)
  t704 = extract<31:24>(v8743)
  t705 = extract<23:16>(v8743)
  t706 = extract<15:8>(v8743)
  t707 = extract<63:56>(v8772)
  t708 = extract<55:48>(v8772)
  t709 = extract<47:40>(v8772)
  t710 = extract<39:32>(v8772)
  t711 = extract<31:24>(v8772)
  t712 = extract<23:16>(v8772)
  t713 = extract<15:8>(v8772)
  t714 = extract<63:56>(v8810)
  t715 = extract<55:48>(v8810)
  t716 = extract<47:40>(v8810)
  t717 = extract<39:32>(v8810)
  t718 = extract<31:24>(v8810)
  t719 = extract<23:16>(v8810)
  t720 = extract<15:8>(v8810)
  t721 = extract<63:56>(v8825)
  t722 = extract<55:48>(v8825)
  t723 = extract<47:40>(v8825)
  t724 = extract<39:32>(v8825)
  t725 = extract<31:24>(v8825)
  t726 = extract<23:16>(v8825)
  t727 = extract<15:8>(v8825)
  t728 = extract<63:56>(v8864)
  t729 = extract<55:48>(v8864)
  t730 = extract<47:40>(v8864)
  t731 = extract<39:32>(v8864)
  t732 = extract<31:24>(v8864)
  t733 = extract<23:16>(v8864)
  t734 = extract<15:8>(v8864)
  t735 = extract<63:56>(v8877)
  t736 = extract<55:48>(v8877)
  t737 = extract<47:40>(v8877)
  t738 = extract<39:32>(v8877)
  t739 = extract<31:24>(v8877)
  t740 = extract<23:16>(v8877)
  t741 = extract<15:8>(v8877)
  t742 = extract<63:56>(v8890)
  t743 = extract<55:48>(v8890)
  t744 = extract<47:40>(v8890)
  t745 = extract<39:32>(v8890)
  t746 = extract<31:24>(v8890)
  t747 = extract<23:16>(v8890)
  t748 = extract<15:8>(v8890)
  t749 = extract<63:56>(v9078)
  t750 = extract<55:48>(v9078)
  t751 = extract<47:40>(v9078)
  t752 = extract<39:32>(v9078)
  t753 = extract<31:24>(v9078)
  t754 = extract<23:16>(v9078)
  t755 = extract<15:8>(v9078)
  t756 = extract<63:56>(v9095)
  t757 = extract<55:48>(v9095)
  t758 = extract<47:40>(v9095)
  t759 = extract<39:32>(v9095)
  t760 = extract<31:24>(v9095)
  t761 = extract<23:16>(v9095)
  t762 = extract<15:8>(v9095)
  t763 = extract<63:56>(v9125)
  t764 = extract<55:48>(v9125)
  t765 = extract<47:40>(v9125)
  t766 = extract<39:32>(v9125)
  t767 = extract<31:24>(v9125)
  t768 = extract<23:16>(v9125)
  t769 = extract<15:8>(v9125)
  t770 = (0xe3424d14 - extract<31:0>(v9938))
  t771 = (v9940 + 0x1cbdb2ec)
  t772 = (extract<31:0>(v9962) - extract<31:0>(v9938))
  t773 = (v9964 - v9949)
  t774 = (v9949 + extract<31:0>(v9938))
  t775 = extract<31:24>(v9982)
  t776 = extract<23:16>(v9982)
  t777 = extract<15:8>(v9982)
  t778 = extract<7:0>(v9982)
  t779 = extract<63:56>(v12412)
  t780 = extract<55:48>(v12412)
  t781 = extract<47:40>(v12412)
  t782 = extract<39:32>(v12412)
  t783 = extract<31:24>(v12412)
  t784 = extract<23:16>(v12412)
  t785 = extract<15:8>(v12412)
  t786 = extract<63:56>(v12502)
  t787 = extract<55:48>(v12502)
  t788 = extract<47:40>(v12502)
  t789 = extract<39:32>(v12502)
  t790 = extract<31:24>(v12502)
  t791 = extract<23:16>(v12502)
  t792 = extract<15:8>(v12502)
  t793 = extract<63:56>(v12719)
  t794 = extract<55:48>(v12719)
  t795 = extract<47:40>(v12719)
  t796 = extract<39:32>(v12719)
  t797 = extract<31:24>(v12719)
  t798 = extract<23:16>(v12719)
  t799 = extract<15:8>(v12719)
  t800 = extract<63:56>(v13125)
  t801 = extract<55:48>(v13125)
  t802 = extract<47:40>(v13125)
  t803 = extract<39:32>(v13125)
  t804 = extract<31:24>(v13125)
  t805 = extract<23:16>(v13125)
  t806 = extract<15:8>(v13125)
  t807 = extract<63:56>(v13138)
  t808 = extract<55:48>(v13138)
  t809 = extract<47:40>(v13138)
  t810 = extract<39:32>(v13138)
  t811 = extract<31:24>(v13138)
  t812 = extract<23:16>(v13138)
  t813 = extract<15:8>(v13138)
  t814 = extract<63:56>(v13037)
  t815 = extract<55:48>(v13037)
  t816 = extract<47:40>(v13037)
  t817 = extract<39:32>(v13037)
  t818 = extract<31:24>(v13037)
  t819 = extract<23:16>(v13037)
  t820 = extract<15:8>(v13037)
  t821 = extract<63:56>(v13432)
  t822 = extract<55:48>(v13432)
  t823 = extract<47:40>(v13432)
  t824 = extract<39:32>(v13432)
  t825 = extract<31:24>(v13432)
  t826 = extract<23:16>(v13432)
  t827 = extract<15:8>(v13432)
  t828 = extract<63:56>(v13590)
  t829 = extract<55:48>(v13590)
  t830 = extract<47:40>(v13590)
  t831 = extract<39:32>(v13590)
  t832 = extract<31:24>(v13590)
  t833 = extract<23:16>(v13590)
  t834 = extract<15:8>(v13590)
  t835 = extract<63:56>(v13796)
  t836 = extract<55:48>(v13796)
  t837 = extract<47:40>(v13796)
  t838 = extract<39:32>(v13796)
  t839 = extract<31:24>(v13796)
  t840 = extract<23:16>(v13796)
  t841 = extract<15:8>(v13796)
  t842 = extract<63:56>(v13811)
  t843 = extract<55:48>(v13811)
  t844 = extract<47:40>(v13811)
  t845 = extract<39:32>(v13811)
  t846 = extract<31:24>(v13811)
  t847 = extract<23:16>(v13811)
  t848 = extract<15:8>(v13811)
  t849 = extract<63:56>(v13824)
  t850 = extract<55:48>(v13824)
  t851 = extract<47:40>(v13824)
  t852 = extract<39:32>(v13824)
  t853 = extract<31:24>(v13824)
  t854 = extract<23:16>(v13824)
  t855 = extract<15:8>(v13824)
  t856 = extract<63:56>(v14030)
  t857 = extract<55:48>(v14030)
  t858 = extract<47:40>(v14030)
  t859 = extract<39:32>(v14030)
  t860 = extract<31:24>(v14030)
  t861 = extract<23:16>(v14030)
  t862 = extract<15:8>(v14030)
  t863 = extract<63:56>(v14157)
  t864 = extract<55:48>(v14157)
  t865 = extract<47:40>(v14157)
  t866 = extract<39:32>(v14157)
  t867 = extract<31:24>(v14157)
  t868 = extract<23:16>(v14157)
  t869 = extract<15:8>(v14157)
  t870 = extract<63:56>(v14222)
  t871 = extract<55:48>(v14222)
  t872 = extract<47:40>(v14222)
  t873 = extract<39:32>(v14222)
  t874 = extract<31:24>(v14222)
  t875 = extract<23:16>(v14222)
  t876 = extract<15:8>(v14222)
  t877 = extract<63:56>(v14251)
  t878 = extract<55:48>(v14251)
  t879 = extract<47:40>(v14251)
  t880 = extract<39:32>(v14251)
  t881 = extract<31:24>(v14251)
  t882 = extract<23:16>(v14251)
  t883 = extract<15:8>(v14251)
  t884 = extract<63:56>(v14450)
  t885 = extract<55:48>(v14450)
  t886 = extract<47:40>(v14450)
  t887 = extract<39:32>(v14450)
  t888 = extract<31:24>(v14450)
  t889 = extract<23:16>(v14450)
  t890 = extract<15:8>(v14450)
  t891 = extract<63:56>(v14426)
  t892 = extract<55:48>(v14426)
  t893 = extract<47:40>(v14426)
  t894 = extract<39:32>(v14426)
  t895 = extract<31:24>(v14426)
  t896 = extract<23:16>(v14426)
  t897 = extract<15:8>(v14426)
  t898 = extract<63:56>(v14448)
  t899 = extract<55:48>(v14448)
  t900 = extract<47:40>(v14448)
  t901 = extract<39:32>(v14448)
  t902 = extract<31:24>(v14448)
  t903 = extract<23:16>(v14448)
  t904 = extract<15:8>(v14448)
  t905 = extract<63:56>(v14434)
  t906 = extract<55:48>(v14434)
  t907 = extract<47:40>(v14434)
  t908 = extract<39:32>(v14434)
  t909 = extract<31:24>(v14434)
  t910 = extract<23:16>(v14434)
  t911 = extract<15:8>(v14434)
  t912 = extract<63:56>(v14466)
  t913 = extract<55:48>(v14466)
  t914 = extract<47:40>(v14466)
  t915 = extract<39:32>(v14466)
  t916 = extract<31:24>(v14466)
  t917 = extract<23:16>(v14466)
  t918 = extract<15:8>(v14466)
  t919 = extract<63:56>(v14456)
  t920 = extract<55:48>(v14456)
  t921 = extract<47:40>(v14456)
  t922 = extract<39:32>(v14456)
  t923 = extract<31:24>(v14456)
  t924 = extract<23:16>(v14456)
  t925 = extract<15:8>(v14456)
  t926 = extract<63:56>(v14464)
  t927 = extract<55:48>(v14464)
  t928 = extract<47:40>(v14464)
  t929 = extract<39:32>(v14464)
  t930 = extract<31:24>(v14464)
  t931 = extract<23:16>(v14464)
  t932 = extract<15:8>(v14464)
  t933 = extract<63:56>(v14470)
  t934 = extract<55:48>(v14470)
  t935 = extract<47:40>(v14470)
  t936 = extract<39:32>(v14470)
  t937 = extract<31:24>(v14470)
  t938 = extract<23:16>(v14470)
  t939 = extract<15:8>(v14470)
  t940 = extract<7:0>(v14771)
  t941 = (0x2 * extract<7:0>(v14771))
  t942 = (0x3 * extract<7:0>(v14771))
  t943 = (0x4 * extract<7:0>(v14771))
  t944 = (0x5 * extract<7:0>(v14771))
  t945 = (0x6 * extract<7:0>(v14771))
  t946 = (0x7 * extract<7:0>(v14771))
  t947 = (0x8 * extract<7:0>(v14771))
  t948 = (0x9 * extract<7:0>(v14771))
  t949 = (0xa * extract<7:0>(v14771))
  t950 = (0xb * extract<7:0>(v14771))
  t951 = (0xc * extract<7:0>(v14771))
  t952 = (0xd * extract<7:0>(v14771))
  t953 = (0xe * extract<7:0>(v14771))
  t954 = (0xf * extract<7:0>(v14771))
  t955 = (0x10 * extract<7:0>(v14771))
  t956 = (0x11 * extract<7:0>(v14771))
  t957 = (0x12 * extract<7:0>(v14771))
  t958 = (0x13 * extract<7:0>(v14771))
  t959 = (0x14 * extract<7:0>(v14771))
  t960 = (0x15 * extract<7:0>(v14771))
  t961 = (0x16 * extract<7:0>(v14771))
  t962 = (0x17 * extract<7:0>(v14771))
  t963 = (0x18 * extract<7:0>(v14771))
  t964 = (0x19 * extract<7:0>(v14771))
  t965 = (0x1a * extract<7:0>(v14771))
  t966 = (0x1b * extract<7:0>(v14771))
  t967 = (0x1c * extract<7:0>(v14771))
  t968 = (0x1d * extract<7:0>(v14771))
  t969 = (0x1e * extract<7:0>(v14771))
  t970 = (0x1f * extract<7:0>(v14771))
  t971 = (0x20 * extract<7:0>(v14771))
  t972 = (0x21 * extract<7:0>(v14771))
  t973 = (0x22 * extract<7:0>(v14771))
  t974 = (0x23 * extract<7:0>(v14771))
  t975 = (0x24 * extract<7:0>(v14771))
  t976 = (0x25 * extract<7:0>(v14771))
  t977 = (0x26 * extract<7:0>(v14771))
  t978 = (0x27 * extract<7:0>(v14771))
  t979 = (0x28 * extract<7:0>(v14771))
  t980 = (0x29 * extract<7:0>(v14771))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14008caf9: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1412d2bdd: mov rbp, rsp
    rbp = v2770;

    // 0x1412d2be7: mov r10, qword ptr [r12 + 0xc0]
    r10 = v2390;

    // 0x1412d2bef: mov r15, qword ptr [r12 + 0x198]
    r15 = v2731;

    // 0x1412d2c1e: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2406;

    // 0x1412d2c4d: mov r11, rsi
    r11 = v2840;

    // 0x1412d2c5e: mov r9, rax
    r9 = v2882;

    // 0x1412d2c61: mov rbx, rax
    rbx = v2882;

    // 0x1412d2c64: xor r9, r8
    r9 = v2897;

    // 0x1412d2c6b: mov rcx, r9
    rcx = v2910;

    // 0x1412d2c72: mov rax, r9
    rax = v2910;

    // 0x1412d2c9a: mov r8, rbx
    r8 = v2901;

    // 0x1412d2c9d: xor r8, rdi
    r8 = v2960;

    // 0x1412d2ca4: mov rcx, r8
    rcx = v2971;

    // 0x1412d2cab: mov r9, r8
    r9 = v2971;

    // 0x1412d2cbf: mov r14, r9
    r14 = v3007;

    // 0x1412d2cd9: mov rdi, rbx
    rdi = v2901;

    // 0x1412d2cdc: mov r13, rbx
    r13 = v2901;

    // 0x1412d2ce3: xor rdi, rax
    rdi = v3029;

    // 0x1412d2cea: mov rcx, rdi
    rcx = v3053;

    // 0x1412d2cf1: mov r9, rdi
    r9 = v3053;

    // 0x1412d2d1d: mov rdi, r10
    rdi = v2792;

    // 0x1412d2d25: or rcx, r8
    rcx = v3022;

    // 0x1412d2d35: mov r9, r13
    r9 = v3033;

    // 0x1412d2d38: xor r9, r8
    r9 = v3148;

    // 0x1412d2d3f: mov rcx, r9
    rcx = v3159;

    // 0x1412d2d46: mov r10, r9
    r10 = v3159;

    // 0x1412d2d84: imul rsi, r10
    rsi = v2941;

    // 0x1412d2d8f: mov r14, qword ptr [rbp - 0x28]
    r14 = v2827;

    // 0x1412d2d93: imul rcx, r14
    rcx = v3260;

    // 0x1412d2daa: mov r8, rsi
    r8 = v3291;

    // 0x1412d2dd1: mov r13, rax
    r13 = v3120;

    // 0x1412d2df3: add rdx, qword ptr [r12 + 0x158]
    rdx = v2059;

    // 0x1412d2e02: mov rdx, qword ptr [r12]
    rdx = v2710;

    // 0x1412d2e0d: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1412d2e19: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1412d2e25: mov rbx, qword ptr [r12 + 0x88]
    rbx = v2058;

    // 0x1412d2e2d: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1412d2e35: mov rax, qword ptr [r12 + 0xe8]
    rax = v2051;

    // 0x1412d2e44: mov r11, qword ptr [r12 + 0x100]
    r11 = v2055;

    // 0x1412d2e4c: mov rdi, qword ptr [r12 + 0x150]
    rdi = v2403;

    // 0x1412d2e5b: mov rdi, qword ptr [r12 + 0x170]
    rdi = v2049;

    // 0x1412d2e86: mov rdi, rdx
    rdi = v3434;

    // 0x1412d2ea7: mov rax, r13
    rax = v3341;

    // 0x1412d2eba: imul r9, r10
    r9 = v3543;

    // 0x1412d2ec1: imul rsi, r14
    rsi = v3583;

    // 0x1412d2ec5: mov rdx, r14
    rdx = v3268;

    // 0x1412d2ee8: mov rcx, r11
    rcx = v3449;

    // 0x1412d2eeb: and r11, rbx
    r11 = t1;

    // 0x1412d2eee: add r11, r11
    r11 = t2;

    // 0x1412d2ef1: lea r9, [rcx + rbx]
    r9 = t3;

    // 0x1412d2ef5: mov r13, rbx
    r13 = v3432;

    // 0x1412d2efc: mov r10, r9
    r10 = v3649;

    // 0x1412d2eff: sub r9, r11
    r9 = t4;

    // 0x1412d2f02: mov r11, rcx
    r11 = v3632;

    // 0x1412d2f05: shr r11, 0x21
    r11 = t5;

    // 0x1412d2f09: shr rbx, 0x21
    rbx = t6;

    // 0x1412d2f0d: and r11d, ebx
    r11 = t7;

    // 0x1412d2f13: mov rax, qword ptr [rbp - 0x30]
    rax = v3291;

    // 0x1412d2f25: mov r14, r13
    r14 = v3651;

    // 0x1412d2f28: and r14, rbx
    r14 = t8;

    // 0x1412d2f2b: and r10, rbx
    r10 = t9;

    // 0x1412d2f35: mov r12, r13
    r12 = v3651;

    // 0x1412d2f38: shr r12, 0x22
    r12 = t10;

    // 0x1412d2f3c: mov r13, rcx
    r13 = v3632;

    // 0x1412d2f46: shr r13, 0x22
    r13 = t11;

    // 0x1412d2f4d: adc r13d, r12d
    r13 = t12;

    // 0x1412d2f50: and r9, rbx
    r9 = t13;

    // 0x1412d2f56: sbb r13d, r11d
    r13 = t14;

    // 0x1412d2f59: shl r13, 0x22
    r13 = t15;

    // 0x1412d2f5d: or r13, r9
    r13 = t16;

    // 0x1412d2f67: sub rcx, r13
    rcx = t17;

    // 0x1412d2f6e: mov r11, rax
    r11 = v3706;

    // 0x1412d2f71: add rcx, r13
    rcx = v3818;

    // 0x1412d2f85: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3514;

    // 0x1412d2f89: mov r8, rcx
    r8 = v3878;

    // 0x1412d2fac: mov rbx, qword ptr [rbp - 0x20]
    rbx = v3220;

    // 0x1412d2fb0: imul r9, rbx
    r9 = v3892;

    // 0x1412d2fb7: mov r12, rdx
    r12 = v3595;

    // 0x1412d2fba: imul r8, rdx
    r8 = v3924;

    // 0x1412d302b: mov rsi, rax
    rsi = v4023;

    // 0x1412d3032: mov r14, r11
    r14 = v3848;

    // 0x1412d3049: add rsi, rax
    rsi = v4066;

    // 0x1412d305d: mov r9, rcx
    r9 = v3878;

    // 0x1412d3080: imul r10, rbx
    r10 = v4125;

    // 0x1412d3087: imul r9, r12
    r9 = v4155;

    // 0x1412d30c3: mov r8, rcx
    r8 = v3878;

    // 0x1412d30e6: imul r9, rbx
    r9 = v4246;

    // 0x1412d30ea: mov r10, rbx
    r10 = v3918;

    // 0x1412d3100: imul r8, r12
    r8 = v4278;

    // 0x1412d3128: mov rax, rcx
    rax = v3878;

    // 0x1412d312b: mov r8, rcx
    r8 = v3878;

    // 0x1412d315b: mov rax, qword ptr [rbp - 0x70]
    rax = v2840;

    // 0x1412d3166: mov rbx, rax
    rbx = v4404;

    // 0x1412d3169: add r13, rdi
    r13 = v4346;

    // 0x1412d317c: imul r9, r10
    r9 = v4394;

    // 0x1412d3183: imul rcx, r12
    rcx = v4447;

    // 0x1412d31b2: add r13, r8
    r13 = v4502;

    // 0x1412d31df: imul rdi, r12
    rdi = v4550;

    // 0x1412d321b: add rax, r8
    rax = v4615;

    // 0x1412d322c: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3432;

    // 0x1412d3230: mov rdi, rdx
    rdi = v4648;

    // 0x1412d3233: xor rdi, r8
    rdi = t18;

    // 0x1412d3236: imul rdi, r8
    rdi = t19;

    // 0x1412d323a: mov rcx, rdi
    rcx = v4659;

    // 0x1412d323d: shr rcx, 0x3c
    rcx = t20;

    // 0x1412d3241: mov r9, rdi
    r9 = v4659;

    // 0x1412d3244: shr r9, 0x20
    r9 = t21;

    // 0x1412d3248: shr r9, cl
    r9 = t22;

    // 0x1412d324b: xor r9, rdi
    r9 = t23;

    // 0x1412d3258: mov r11, rdx
    r11 = v4648;

    // 0x1412d325b: xor r11, r10
    r11 = t24;

    // 0x1412d325e: imul r11, r10
    r11 = t25;

    // 0x1412d3262: mov rcx, r11
    rcx = v4706;

    // 0x1412d3265: shr rcx, 0x3c
    rcx = t26;

    // 0x1412d3269: mov rdi, r11
    rdi = v4706;

    // 0x1412d326c: shr rdi, 0x20
    rdi = t27;

    // 0x1412d3270: shr rdi, cl
    rdi = t28;

    // 0x1412d3273: imul r9, r8
    r9 = t29;

    // 0x1412d3277: xor rdi, r11
    rdi = t30;

    // 0x1412d327a: imul rdi, r10
    rdi = t31;

    // 0x1412d3288: mov r8, rbx
    r8 = v4415;

    // 0x1412d328b: mov r12, rbx
    r12 = v4415;

    // 0x1412d3299: xor r9, rdi
    r9 = t32;

    // 0x1412d32a6: mov r11, rdx
    r11 = v4648;

    // 0x1412d32a9: xor r11, r10
    r11 = t33;

    // 0x1412d32ac: imul r11, r10
    r11 = t34;

    // 0x1412d32b0: mov rcx, r11
    rcx = v4789;

    // 0x1412d32b3: shr rcx, 0x3c
    rcx = t35;

    // 0x1412d32b7: mov rbx, r11
    rbx = v4789;

    // 0x1412d32ba: shr rbx, 0x20
    rbx = t36;

    // 0x1412d32be: shr rbx, cl
    rbx = t37;

    // 0x1412d32cb: add rax, r8
    rax = v4818;

    // 0x1412d32ce: add rax, r9
    rax = t38;

    // 0x1412d32d5: xor rbx, r11
    rbx = t39;

    // 0x1412d32d8: imul rbx, r10
    rbx = t40;

    // 0x1412d32dc: xor rbx, rdi
    rbx = t41;

    // 0x1412d32e9: xor r9, rbx
    r9 = t42;

    // 0x1412d32f6: mov r11, rdx
    r11 = v4648;

    // 0x1412d32f9: xor r11, r10
    r11 = t43;

    // 0x1412d32fc: imul r11, r10
    r11 = t44;

    // 0x1412d3300: mov rcx, r11
    rcx = v4885;

    // 0x1412d3303: shr rcx, 0x3c
    rcx = t45;

    // 0x1412d3307: mov rbx, r11
    rbx = v4885;

    // 0x1412d330a: shr rbx, 0x20
    rbx = t46;

    // 0x1412d330e: shr rbx, cl
    rbx = t47;

    // 0x1412d3311: xor rbx, r11
    rbx = t48;

    // 0x1412d3314: imul rbx, r10
    rbx = t49;

    // 0x1412d3318: xor rbx, rdi
    rbx = t50;

    // 0x1412d3325: xor rcx, rbx
    rcx = t51;

    // 0x1412d3328: mov rax, r14
    rax = v4062;

    // 0x1412d3372: or rcx, r9
    rcx = t52;

    // 0x1412d337d: sete bl
    rbx = t53;

    // 0x1412d338a: xor rdx, r11
    rdx = t54;

    // 0x1412d338d: imul rdx, r11
    rdx = t55;

    // 0x1412d3391: mov rcx, rdx
    rcx = v5050;

    // 0x1412d3394: shr rcx, 0x3c
    rcx = t56;

    // 0x1412d3398: mov r12, rdx
    r12 = v5050;

    // 0x1412d339b: shr r12, 0x20
    r12 = t57;

    // 0x1412d339f: shr r12, cl
    r12 = t58;

    // 0x1412d33a2: mov rax, qword ptr [rbp - 0x40]
    rax = v4307;

    // 0x1412d33aa: xor r12, rdx
    r12 = t59;

    // 0x1412d33ad: imul r12, r11
    r12 = t60;

    // 0x1412d33b1: xor r12, rdi
    r12 = t61;

    // 0x1412d33c3: sete cl
    rcx = t62;

    // 0x1412d33c6: mov r9, rcx
    r9 = v5123;

    // 0x1412d33d3: mov r11, qword ptr [rbp - 0x48]
    r11 = v3477;

    // 0x1412d33d7: mov rdi, r11
    rdi = v5129;

    // 0x1412d33da: xor rdi, rax
    rdi = v5127;

    // 0x1412d33e1: mov rcx, rdi
    rcx = v5140;

    // 0x1412d33e8: mov rsi, rdi
    rsi = v5140;

    // 0x1412d33f2: and r9d, ebx
    r9 = t63;

    // 0x1412d33f5: mov rdx, r9
    rdx = v5170;

    // 0x1412d340d: mov r9, r11
    r9 = v5129;

    // 0x1412d3410: xor r9, rdi
    r9 = v5201;

    // 0x1412d3417: mov rcx, r9
    rcx = v5212;

    // 0x1412d341e: mov rax, r9
    rax = v5212;

    // 0x1412d3425: shr rax, cl
    rax = v5227;

    // 0x1412d343f: mov rbx, rcx
    rbx = v5261;

    // 0x1412d3453: mov rdi, r11
    rdi = v5129;

    // 0x1412d3456: mov r12, r11
    r12 = v5129;

    // 0x1412d3459: xor rdi, rsi
    rdi = v5281;

    // 0x1412d3460: mov rcx, rdi
    rcx = v5294;

    // 0x1412d3467: mov r9, rdi
    r9 = v5294;

    // 0x1412d348f: mov rdi, qword ptr [rbp - 0x10]
    rdi = v4828;

    // 0x1412d3493: imul rdi, rdx
    rdi = t64;

    // 0x1412d349e: mov r14, qword ptr [rbp - 0x28]
    r14 = v2827;

    // 0x1412d34a9: sub r8, rdi
    r8 = t65;

    // 0x1412d34b6: add r11, r8
    r11 = t66;

    // 0x1412d34b9: imul r11, rcx
    r11 = v5410;

    // 0x1412d34bd: mov rcx, rbx
    rcx = v5268;

    // 0x1412d34d0: mov rdi, r12
    rdi = v5285;

    // 0x1412d34d3: xor rdi, rsi
    rdi = v5433;

    // 0x1412d34da: mov rcx, rdi
    rcx = v5444;

    // 0x1412d34e1: mov r9, rdi
    r9 = v5444;

    // 0x1412d34e8: shr r9, cl
    r9 = v5459;

    // 0x1412d34f5: mov rdx, qword ptr [rbp - 0x18]
    rdx = v4627;

    // 0x1412d3507: mov rdi, r14
    rdi = v5380;

    // 0x1412d3530: mov rbx, rdx
    rbx = v5543;

    // 0x1412d3541: mov rsi, r12
    rsi = v5285;

    // 0x1412d3544: xor rsi, rdx
    rsi = v5563;

    // 0x1412d354b: mov rcx, rsi
    rcx = v5574;

    // 0x1412d3552: mov r9, rsi
    r9 = v5574;

    // 0x1412d356d: lea rax, [r8 + r9]
    rax = t67;

    // 0x1412d3571: sub rax, r11
    rax = t68;

    // 0x1412d357e: add r10, rax
    r10 = t69;

    // 0x1412d3581: mov rdx, qword ptr [rbp - 0x20]
    rdx = v3220;

    // 0x1412d3595: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2901;

    // 0x1412d3599: xor rsi, rax
    rsi = v5672;

    // 0x1412d35a0: mov rcx, rsi
    rcx = v5683;

    // 0x1412d35a7: mov rdi, rsi
    rdi = v5683;

    // 0x1412d35c4: lea rax, [r8 + rdi]
    rax = t70;

    // 0x1412d35c8: sub rax, r11
    rax = t71;

    // 0x1412d35cb: sub rax, r10
    rax = v5747;

    // 0x1412d35d8: add rdi, rax
    rdi = t72;

    // 0x1412d35db: imul rdi, rdx
    rdi = v5765;

    // 0x1412d35df: lea rcx, [r11 + r10]
    rcx = v5418;

    // 0x1412d35ea: mov rax, r8
    rax = v5400;

    // 0x1412d35ed: sub rax, rcx
    rax = t73;

    // 0x1412d35f0: sub rax, rdi
    rax = t74;

    // 0x1412d35fd: add r9, rax
    r9 = t75;

    // 0x1412d360a: mov r15, qword ptr [rbp - 0x70]
    r15 = v2840;

    // 0x1412d360e: mov rbx, r15
    rbx = v5820;

    // 0x1412d3611: xor rbx, rdx
    rbx = v5818;

    // 0x1412d3618: mov rcx, rbx
    rcx = v5831;

    // 0x1412d361f: mov rax, rbx
    rax = v5831;

    // 0x1412d3636: mov r14, r15
    r14 = v5820;

    // 0x1412d3639: xor r14, rbx
    r14 = v5867;

    // 0x1412d3640: mov rcx, r14
    rcx = v5878;

    // 0x1412d3647: mov r12, r14
    r12 = v5878;

    // 0x1412d365c: mov rsi, qword ptr [rbp - 0x30]
    rsi = v3291;

    // 0x1412d368f: mov r14, r15
    r14 = v5820;

    // 0x1412d3692: mov r13, r15
    r13 = v5820;

    // 0x1412d3695: xor r14, rbx
    r14 = v5976;

    // 0x1412d369c: mov rcx, r14
    rcx = v5989;

    // 0x1412d36a3: mov r12, r14
    r12 = v5989;

    // 0x1412d36d5: xor r15, r14
    r15 = v6062;

    // 0x1412d36dc: mov rcx, r15
    rcx = v6071;

    // 0x1412d36e3: mov r12, r15
    r12 = v6071;

    // 0x1412d36ea: shr r12, cl
    r12 = v6086;

    // 0x1412d370e: mov r12, rcx
    r12 = v6132;

    // 0x1412d371b: mov r14, r13
    r14 = v5980;

    // 0x1412d371e: xor r14, rbx
    r14 = v6141;

    // 0x1412d3725: mov rcx, r14
    rcx = v6152;

    // 0x1412d372c: mov r15, r14
    r15 = v6152;

    // 0x1412d374b: add r8, r15
    r8 = t76;

    // 0x1412d374e: sub r8, r11
    r8 = t77;

    // 0x1412d3751: sub r8, r10
    r8 = v6236;

    // 0x1412d3754: sub r8, rdi
    r8 = t78;

    // 0x1412d3757: sub r8, r9
    r8 = v6252;

    // 0x1412d3764: add rax, r8
    rax = t79;

    // 0x1412d3767: mov rcx, qword ptr [rbp - 0x50]
    rcx = v5008;

    // 0x1412d376b: add rcx, qword ptr [rbp - 0x90]
    rcx = v3393;

    // 0x1412d3772: add rcx, qword ptr [rbp - 0x10]
    rcx = t80;

    // 0x1412d3776: add rcx, qword ptr [rbp - 0x98]
    rcx = t81;

    // 0x1412d377d: add rcx, rdi
    rcx = t82;

    // 0x1412d3780: add rcx, r9
    rcx = v6304;

    // 0x1412d3783: mov rdx, rcx
    rdx = v6312;

    // 0x1412d3790: add rcx, rdx
    rcx = t83;

    // 0x1412d3797: add rcx, rax
    rcx = v6324;

    // 0x1412d37a3: mov r8, qword ptr [rbp - 0x38]
    r8 = v3432;

    // 0x1412d37a7: mov eax, r8d
    rax = t84;

    // 0x1412d37aa: and eax, ecx
    rax = t85;

    // 0x1412d37ac: add eax, eax
    rax = t86;

    // 0x1412d37ae: lea edx, [r8 + rcx]
    rdx = t87;

    // 0x1412d37b8: and edx, r12d
    rdx = t88;

    // 0x1412d37bb: neg eax
    rax = t89;

    // 0x1412d37bd: lea r9d, [r8 + rax]
    r9 = t90;

    // 0x1412d37c1: add r9d, 0xcfac7
    r9 = t91;

    // 0x1412d37c8: and r9d, r12d
    r9 = t92;

    // 0x1412d37cb: mov rax, r8
    rax = v6357;

    // 0x1412d37ce: shr rax, 0x15
    rax = t93;

    // 0x1412d37d2: mov r14, r8
    r14 = v6357;

    // 0x1412d37d5: shr r14, 0x14
    r14 = t94;

    // 0x1412d37d9: and r14d, 0x10d91e
    r14 = t95;

    // 0x1412d37e5: setb r10b
    r10 = t96;

    // 0x1412d37ef: seta r13b
    r13 = t97;

    // 0x1412d37f3: add eax, r10d
    rax = t98;

    // 0x1412d37ff: lea esi, [rax + rcx]
    rsi = t99;

    // 0x1412d3802: mov edx, esi
    rdx = t99;

    // 0x1412d3804: sub esi, r14d
    rsi = t100;

    // 0x1412d3807: sub esi, r13d
    rsi = t101;

    // 0x1412d380a: mov ebx, esi
    rbx = t101;

    // 0x1412d380c: shl rsi, 0x15
    rsi = t102;

    // 0x1412d3810: or r9, rsi
    r9 = t103;

    // 0x1412d3813: and edx, r12d
    rdx = t104;

    // 0x1412d3816: and ebx, r12d
    rbx = t105;

    // 0x1412d3819: mov rsi, r8
    rsi = v6357;

    // 0x1412d381c: shr rsi, 0x2a
    rsi = t106;

    // 0x1412d3820: mov r15, r8
    r15 = v6357;

    // 0x1412d3823: shr r15, 0x29
    r15 = t107;

    // 0x1412d3827: and r15d, 0x1dd8cb
    r15 = t108;

    // 0x1412d3832: setb dil
    rdi = t109;

    // 0x1412d383e: sete r11b
    r11 = t110;

    // 0x1412d3842: mov ecx, r11d
    rcx = t111;

    // 0x1412d3845: and ecx, r10d
    rcx = t112;

    // 0x1412d3848: or ecx, edi
    rcx = t113;

    // 0x1412d384f: seta r10b
    r10 = t114;

    // 0x1412d3853: or r14d, r13d
    r14 = t115;

    // 0x1412d3856: neg r14d
    r14 = t116;

    // 0x1412d3862: sete dl
    rdx = t117;

    // 0x1412d3865: add ecx, esi
    rcx = t118;

    // 0x1412d3871: and r14, r9
    r14 = t119;

    // 0x1412d3874: mov r9d, edx
    r9 = t120;

    // 0x1412d3877: and r9d, r13d
    r9 = t121;

    // 0x1412d387a: or r9d, r10d
    r9 = t122;

    // 0x1412d3882: lea eax, [rcx + rbx]
    rax = t123;

    // 0x1412d3885: mov esi, eax
    rsi = t123;

    // 0x1412d3887: and esi, r12d
    rsi = t124;

    // 0x1412d388a: sub eax, r15d
    rax = t125;

    // 0x1412d388d: sub eax, r9d
    rax = t126;

    // 0x1412d3890: and r12d, eax
    r12 = t127;

    // 0x1412d3893: shl rax, 0x2a
    rax = t128;

    // 0x1412d3897: or r14, rax
    r14 = t129;

    // 0x1412d389a: mov rax, r8
    rax = v6357;

    // 0x1412d389d: shr rax, 0x3f
    rax = t130;

    // 0x1412d38a1: shr r8, 0x3e
    r8 = t131;

    // 0x1412d38a5: xor r8d, eax
    r8 = t132;

    // 0x1412d38a8: and r11b, byte ptr [rbp - 0x50]
    r11 = t133;

    // 0x1412d38ac: or dil, r11b
    rdi = t134;

    // 0x1412d38b5: sete al
    rax = t135;

    // 0x1412d38b8: and al, dil
    rax = t136;

    // 0x1412d38bd: setb cl
    rcx = t137;

    // 0x1412d38c0: or cl, al
    rcx = t138;

    // 0x1412d38c2: xor cl, r8b
    rcx = t139;

    // 0x1412d38c5: and dl, r13b
    rdx = t140;

    // 0x1412d38c8: or r10b, dl
    r10 = t141;

    // 0x1412d38cb: add r9d, r15d
    r9 = t142;

    // 0x1412d38ce: neg r9d
    r9 = t143;

    // 0x1412d38d8: sete al
    rax = t144;

    // 0x1412d38db: and al, r10b
    rax = t145;

    // 0x1412d38e1: seta dl
    rdx = t146;

    // 0x1412d38e4: or dl, al
    rdx = t147;

    // 0x1412d38e6: xor dl, cl
    rdx = t148;

    // 0x1412d38e8: movzx eax, dl
    rax = t149;

    // 0x1412d38eb: shl rax, 0x3f
    rax = t150;

    // 0x1412d38ef: btr r14, 0x3f
    r14 = t151;

    // 0x1412d38f4: or r14, rax
    r14 = t152;

    // 0x1412d38f7: mov rdi, qword ptr [rbp - 0x80]
    rdi = v5170;

    // 0x1412d38fb: mov r8, rdi
    r8 = v6945;

    // 0x1412d38fe: mov r9, qword ptr [rbp - 0x88]
    r9 = v4415;

    // 0x1412d3905: or r8, r9
    r8 = v6947;

    // 0x1412d3908: mov r11, qword ptr [rbp - 0xc0]
    r11 = v3406;

    // 0x1412d390f: sub r11, r14
    r11 = t153;

    // 0x1412d3912: mov rax, r11
    rax = v6960;

    // 0x1412d3915: imul rax, r8
    rax = t154;

    // 0x1412d3919: mov rsi, qword ptr [rbp - 0x48]
    rsi = v3477;

    // 0x1412d391d: sub rsi, r14
    rsi = t155;

    // 0x1412d3920: sub rsi, rax
    rsi = t156;

    // 0x1412d3923: sub r11, rax
    r11 = t157;

    // 0x1412d3926: add rax, r14
    rax = t158;

    // 0x1412d3929: mov rcx, rsi
    rcx = v6984;

    // 0x1412d392c: mov r12, qword ptr [rbp - 0x40]
    r12 = v5382;

    // 0x1412d3930: imul rcx, r12
    rcx = v7008;

    // 0x1412d3934: add rax, rcx
    rax = t159;

    // 0x1412d3937: sub r11, rcx
    r11 = t160;

    // 0x1412d393a: sub rsi, rcx
    rsi = t161;

    // 0x1412d393d: mov rdx, qword ptr [rbp - 0x18]
    rdx = v5543;

    // 0x1412d3941: or rdx, qword ptr [rbp - 0x20]
    rdx = v5654;

    // 0x1412d3945: mov rcx, r11
    rcx = v7024;

    // 0x1412d3948: imul rcx, rdx
    rcx = v7049;

    // 0x1412d394c: mov r13, rdx
    r13 = v7042;

    // 0x1412d3953: add rax, rcx
    rax = t162;

    // 0x1412d3956: sub rsi, rcx
    rsi = t163;

    // 0x1412d3959: sub r11, rcx
    r11 = t164;

    // 0x1412d395c: mov rdx, qword ptr [rbp - 0x60]
    rdx = v5933;

    // 0x1412d3964: add rax, rsi
    rax = v7068;

    // 0x1412d3967: sub r11, rsi
    r11 = v7084;

    // 0x1412d396a: mov rsi, qword ptr [rbp - 0x58]
    rsi = v6181;

    // 0x1412d3972: add r11, rax
    r11 = v7098;

    // 0x1412d3983: mov rbx, qword ptr [rbp - 0xd0]
    rbx = v3419;

    // 0x1412d398a: imul r10, rbx
    r10 = t165;

    // 0x1412d3996: or rax, rdi
    rax = t166;

    // 0x1412d399d: mov rdi, rax
    rdi = v7149;

    // 0x1412d39a0: imul rdi, rbx
    rdi = t167;

    // 0x1412d39ae: mov rax, rdi
    rax = v7169;

    // 0x1412d39b1: imul rax, r9
    rax = t168;

    // 0x1412d39b5: add rax, r10
    rax = t169;

    // 0x1412d39b8: imul rdi, rcx
    rdi = t170;

    // 0x1412d39c6: mov r15, qword ptr [rbp - 0x68]
    r15 = v2794;

    // 0x1412d39de: imul r10, rbx
    r10 = t171;

    // 0x1412d39e2: imul rbx, r9
    rbx = t172;

    // 0x1412d39e6: add r10, qword ptr [rbp - 0x78]
    r10 = t173;

    // 0x1412d39ea: add r10, rdi
    r10 = t174;

    // 0x1412d39ed: add rcx, r10
    rcx = t175;

    // 0x1412d39f0: imul rcx, r12
    rcx = v7240;

    // 0x1412d39f4: sub rdi, rcx
    rdi = t176;

    // 0x1412d39f7: add rdi, rbx
    rdi = t177;

    // 0x1412d3a07: add r9, r10
    r9 = t178;

    // 0x1412d3a0a: add rax, rcx
    rax = t179;

    // 0x1412d3a0d: sub r9, rcx
    r9 = t180;

    // 0x1412d3a10: mov rcx, r13
    rcx = v7055;

    // 0x1412d3a13: imul rcx, rdi
    rcx = v7260;

    // 0x1412d3a17: sub r9, rcx
    r9 = t181;

    // 0x1412d3a24: add r10, r9
    r10 = t182;

    // 0x1412d3a27: add rax, rcx
    rax = t183;

    // 0x1412d3a2a: sub rdi, rcx
    rdi = t184;

    // 0x1412d3a2d: mov r13, rdx
    r13 = v7092;

    // 0x1412d3a34: add rax, r10
    rax = v7325;

    // 0x1412d3a37: sub rdi, r10
    rdi = v7333;

    // 0x1412d3a3e: add rdi, rax
    rdi = v7347;

    // 0x1412d3a4e: mov rax, qword ptr [rbp - 0x100]
    rax = v3436;

    // 0x1412d3a55: sub rax, r9
    rax = t185;

    // 0x1412d3a62: add rcx, rax
    rcx = t186;

    // 0x1412d3a65: mov rbx, qword ptr [rbp - 0xa0]
    rbx = v5519;

    // 0x1412d3a86: mov r12, qword ptr [rbp - 0xe8]
    r12 = v2673;

    // 0x1412d3a8d: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6336;

    // 0x1412d3a9f: setne bl
    rbx = t187;

    // 0x1412d3aa2: or bl, r10b
    rbx = t187;

    // 0x1412d3aa5: and bl, al
    rbx = t188;

    // 0x1412d3aaa: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5654;

    // 0x1412d3ab0: mov rdi, rax
    rdi = v7490;

    // 0x1412d3ab3: imul rdi, rcx
    rdi = v7396;

    // 0x1412d3ac7: sub r10, rdi
    r10 = t189;

    // 0x1412d3ad4: add r11, r10
    r11 = t190;

    // 0x1412d3ad7: sub rcx, rdi
    rcx = t191;

    // 0x1412d3ada: add rdi, r9
    rdi = t192;

    // 0x1412d3ae1: sub rcx, r11
    rcx = v7538;

    // 0x1412d3ae4: add rdi, r11
    rdi = v7546;

    // 0x1412d3af1: add r9, rdi
    r9 = t193;

    // 0x1412d3af8: add r9, rcx
    r9 = v7576;

    // 0x1412d3b03: mov rdi, qword ptr [rbp - 0x70]
    rdi = v2840;

    // 0x1412d3b07: mov r10, qword ptr [rbp - 0xc8]
    r10 = v3975;

    // 0x1412d3b22: mov rdi, qword ptr [rbp - 0xd8]
    rdi = v4023;

    // 0x1412d3b29: sub rdi, rax
    rdi = v7633;

    // 0x1412d3b2c: sub rcx, rax
    rcx = v7621;

    // 0x1412d3b2f: add rax, qword ptr [rbp - 0xe0]
    rax = v4066;

    // 0x1412d3b3a: sub rcx, rdi
    rcx = v7643;

    // 0x1412d3b3d: add rax, rdi
    rax = v7659;

    // 0x1412d3b44: mov r15, rsi
    r15 = v7114;

    // 0x1412d3b47: add rax, rcx
    rax = v7679;

    // 0x1412d3b5c: mov rax, qword ptr [rbp - 0xf0]
    rax = v3818;

    // 0x1412d3b63: imul rcx, rax
    rcx = t194;

    // 0x1412d3b67: mov r9, qword ptr [rbp - 0xf8]
    r9 = v3632;

    // 0x1412d3b6e: sub rax, r9
    rax = t195;

    // 0x1412d3b71: mov rbx, qword ptr [rbp - 0x18]
    rbx = v5543;

    // 0x1412d3b75: mov rdi, rbx
    rdi = v7722;

    // 0x1412d3b78: mov r11, qword ptr [rbp - 0x40]
    r11 = v5382;

    // 0x1412d3b7c: or rdi, r11
    rdi = v7726;

    // 0x1412d3b7f: imul rdi, rax
    rdi = v7714;

    // 0x1412d3b83: sub rcx, r9
    rcx = t196;

    // 0x1412d3b86: sub rcx, rdi
    rcx = t197;

    // 0x1412d3b89: imul rcx, rdx
    rcx = v7747;

    // 0x1412d3b8d: add rcx, rdi
    rcx = t198;

    // 0x1412d3b90: add r9, rcx
    r9 = t199;

    // 0x1412d3b93: mov rax, rsi
    rax = v7114;

    // 0x1412d3b96: or rax, r13
    rax = v7341;

    // 0x1412d3b99: neg rcx
    rcx = t200;

    // 0x1412d3ba0: add rcx, r9
    rcx = v7767;

    // 0x1412d3bab: mov rcx, rax
    rcx = v7777;

    // 0x1412d3bae: or rcx, r8
    rcx = v6951;

    // 0x1412d3bb1: or rcx, r11
    rcx = t201;

    // 0x1412d3bb4: or rcx, rdx
    rcx = t202;

    // 0x1412d3bb7: or rcx, rbx
    rcx = v7831;

    // 0x1412d3bba: mov r9, qword ptr [rbp - 0x110]
    r9 = v3451;

    // 0x1412d3bc1: sub r9, r14
    r9 = t203;

    // 0x1412d3bc4: imul r9, rcx
    r9 = t204;

    // 0x1412d3bc8: add r9, r14
    r9 = t205;

    // 0x1412d3be5: or rax, qword ptr [rbp - 0x48]
    rax = v7149;

    // 0x1412d3be9: or rax, r11
    rax = t206;

    // 0x1412d3bec: or rax, rdx
    rax = t207;

    // 0x1412d3bef: mov rdi, rdx
    rdi = v7488;

    // 0x1412d3bf2: or rax, rbx
    rax = v7898;

    // 0x1412d3bf5: imul rax, qword ptr [rbp - 0x128]
    rax = t208;

    // 0x1412d3bfd: add rax, rcx
    rax = v7914;

    // 0x1412d3c16: mov rsi, qword ptr [rbp - 0x120]
    rsi = v3464;

    // 0x1412d3c1d: sub rsi, rcx
    rsi = t209;

    // 0x1412d3c2a: add rax, rsi
    rax = t210;

    // 0x1412d3c2d: imul r8, rax
    r8 = t211;

    // 0x1412d3c31: add rcx, r8
    rcx = t212;

    // 0x1412d3c34: mov r9, r10
    r9 = v7609;

    // 0x1412d3c37: sub r9, rcx
    r9 = t213;

    // 0x1412d3c44: add rsi, r9
    rsi = t214;

    // 0x1412d3c47: imul rsi, r11
    rsi = v7990;

    // 0x1412d3c4b: add r8, rsi
    r8 = t215;

    // 0x1412d3c4e: sub rax, r8
    rax = t216;

    // 0x1412d3c51: mov r8, qword ptr [rbp - 0x38]
    r8 = v7042;

    // 0x1412d3c55: imul r8, rax
    r8 = v8010;

    // 0x1412d3c59: mov rdx, qword ptr [rbp - 0x108]
    rdx = v3984;

    // 0x1412d3c60: sub rdx, rcx
    rdx = t217;

    // 0x1412d3c63: sub rdx, rsi
    rdx = t218;

    // 0x1412d3c66: sub rdx, r8
    rdx = t219;

    // 0x1412d3c69: mov r9, rdx
    r9 = v8042;

    // 0x1412d3c76: add rdx, r9
    rdx = t220;

    // 0x1412d3c79: add rsi, rcx
    rsi = t221;

    // 0x1412d3c7c: sub rax, r8
    rax = t222;

    // 0x1412d3c7f: add rsi, r8
    rsi = t223;

    // 0x1412d3c86: sub rax, rdx
    rax = v8070;

    // 0x1412d3c89: add rsi, rdx
    rsi = v8078;

    // 0x1412d3c96: add rcx, rsi
    rcx = t224;

    // 0x1412d3c9d: add rcx, rax
    rcx = v8108;

    // 0x1412d3cbd: mov rdx, qword ptr [rbp - 0x28]
    rdx = v5723;

    // 0x1412d3cc1: sub rdx, rax
    rdx = v8153;

    // 0x1412d3cd1: imul rcx, rdi
    rcx = v8165;

    // 0x1412d3cd5: mov rdx, qword ptr [rbp - 0x30]
    rdx = v6210;

    // 0x1412d3cd9: sub rdx, rax
    rdx = v8177;

    // 0x1412d3cdf: mov rsi, rdx
    rsi = v8187;

    // 0x1412d3cef: add rax, qword ptr [rbp - 0x90]
    rax = v3393;

    // 0x1412d3d0a: add rcx, rdx
    rcx = v8225;

    // 0x1412d3d27: mov r8, qword ptr [rbp - 0x88]
    r8 = v4415;

    // 0x1412d3d4a: add rax, r8
    rax = v8280;

    // 0x1412d3d4d: imul rax, qword ptr [rbp - 0x80]
    rax = t225;

    // 0x1412d3d52: sub r8, rax
    r8 = t226;

    // 0x1412d3d5f: add rcx, r8
    rcx = t227;

    // 0x1412d3d62: imul rcx, r11
    rcx = v8304;

    // 0x1412d3d66: sub r8, rcx
    r8 = t228;

    // 0x1412d3d73: add rdx, r8
    rdx = t229;

    // 0x1412d3d7a: sub r8, rdx
    r8 = v8316;

    // 0x1412d3d87: add rsi, r8
    rsi = t230;

    // 0x1412d3d8a: imul rsi, rdi
    rsi = v8348;

    // 0x1412d3d8e: sub r8, rsi
    r8 = t231;

    // 0x1412d3d9b: add rdi, r8
    rdi = t232;

    // 0x1412d3da2: sub r8, rdi
    r8 = v8360;

    // 0x1412d3da5: mov r9, r8
    r9 = v8382;

    // 0x1412d3db2: add r8, r9
    r8 = t233;

    // 0x1412d3db9: mov r9, r10
    r9 = v8270;

    // 0x1412d3dbc: add r9, qword ptr [rbp - 0x78]
    r9 = v2792;

    // 0x1412d3dc0: add r9, rax
    r9 = t234;

    // 0x1412d3dc3: add r9, rcx
    r9 = t235;

    // 0x1412d3dc6: add r9, rdx
    r9 = v8424;

    // 0x1412d3dc9: add r9, rsi
    r9 = t236;

    // 0x1412d3dcc: add r9, rdi
    r9 = v8440;

    // 0x1412d3dcf: add r9, r8
    r9 = v8448;

    // 0x1412d3dd2: add r9, qword ptr [rbp - 0x10]
    r9 = t237;

    // 0x1412d3de0: add rax, r9
    rax = t238;

    // 0x1412d3dea: pop rbp
    rbp = v2057;

    // 0x14217adb3: mov rbp, rsp
    rbp = v8495;

    // 0x14217adbd: mov rax, qword ptr [r12]
    rax = v7435;

    // 0x14217adc8: mov r11, qword ptr [r12 + 0x198]
    r11 = v8237;

    // 0x14217adef: mov rdi, rcx
    rdi = v8558;

    // 0x14217adf2: mov r8, qword ptr [r12 + 0xc0]
    r8 = v2390;

    // 0x14217ae01: mov rsi, rcx
    rsi = v8564;

    // 0x14217ae1b: imul rax, rdi
    rax = v8597;

    // 0x14217ae1f: mov r10, rdi
    r10 = v8560;

    // 0x14217ae68: imul rdx, rdi
    rdx = v8673;

    // 0x14217ae6c: mov r13, rdi
    r13 = v8644;

    // 0x14217ae82: mov r9, rdi
    r9 = v8704;

    // 0x14217aea5: mov rsi, qword ptr [r12 + 8]
    rsi = v7120;

    // 0x14217aeb4: mov rdx, qword ptr [r12 + 0x30]
    rdx = v7367;

    // 0x14217aec4: add rax, rdi
    rax = v8764;

    // 0x14217aed3: mov rdx, qword ptr [r12 + 0x88]
    rdx = v2058;

    // 0x14217aedf: mov r15, qword ptr [r12 + 0xa8]
    r15 = v2315;

    // 0x14217aee7: mov rdx, qword ptr [r12 + 0xe8]
    rdx = v7588;

    // 0x14217aefd: mov rdx, qword ptr [r12 + 0xf0]
    rdx = v7685;

    // 0x14217af09: mov rdx, qword ptr [r12 + 0x100]
    rdx = v7796;

    // 0x14217af11: mov rdi, qword ptr [r12 + 0x150]
    rdi = v7859;

    // 0x14217af1d: mov rdi, qword ptr [r12 + 0x158]
    rdi = v7918;

    // 0x14217af2c: mov rdi, qword ptr [r12 + 0x170]
    rdi = v8120;

    // 0x14217af5d: mov rdi, rcx
    rdi = v8927;

    // 0x14217af74: mov r12, r10
    r12 = v8609;

    // 0x14217af77: imul rax, r10
    rax = v8958;

    // 0x14217af9b: imul rdi, r13
    rdi = v8999;

    // 0x14217afc2: mov r10, r15
    r10 = v8823;

    // 0x14217afcc: add rax, r8
    rax = v9056;

    // 0x14217afd9: imul rsi, rdx
    rsi = t239;

    // 0x14217afee: imul rdi, rdx
    rdi = t240;

    // 0x14217b005: add rdx, rsi
    rdx = v9078;

    // 0x14217b023: mov rdx, rcx
    rdx = v8927;

    // 0x14217b036: imul rbx, r12
    rbx = v9167;

    // 0x14217b05a: mov rcx, r13
    rcx = v8685;

    // 0x14217b05d: imul rdx, r13
    rdx = v9206;

    // 0x14217b08b: mov r8, r9
    r8 = v8706;

    // 0x14217b092: add rbx, rsi
    rbx = v9263;

    // 0x14217b0b9: mov r9, rdx
    r9 = v9298;

    // 0x14217b0c9: mov rsi, rdx
    rsi = v9337;

    // 0x14217b0e9: mov r14, rsi
    r14 = v9345;

    // 0x14217b0ec: mov r15, rsi
    r15 = v9345;

    // 0x14217b0f6: imul r14, r13
    r14 = v9374;

    // 0x14217b0fa: mov rax, rdx
    rax = v9366;

    // 0x14217b0fd: mov rdi, rdx
    rdi = v9366;

    // 0x14217b11b: mov r13, r9
    r13 = v9333;

    // 0x14217b128: mov r8, rdx
    r8 = v9422;

    // 0x14217b132: add r14, rax
    r14 = v9416;

    // 0x14217b142: mov rdx, qword ptr [rbp - 0x70]
    rdx = v8562;

    // 0x14217b16d: imul r9, r12
    r9 = v9529;

    // 0x14217b191: imul rdx, rcx
    rdx = v9568;

    // 0x14217b1bb: mov r10, qword ptr [rbp - 0x28]
    r10 = v8706;

    // 0x14217b1c3: add r9, rsi
    r9 = v9623;

    // 0x14217b1c6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v8849;

    // 0x14217b1e1: mov r13, rdx
    r13 = v9657;

    // 0x14217b1e4: imul r13, r12
    r13 = v9676;

    // 0x14217b1ec: mov rax, r15
    rax = v9376;

    // 0x14217b1f2: mov rsi, rcx
    rsi = v9214;

    // 0x14217b1f9: mov rdx, rdi
    rdx = v9395;

    // 0x14217b1ff: sub rdx, rax
    rdx = v9711;

    // 0x14217b205: add r13, rax
    r13 = v9705;

    // 0x14217b20c: add r13, rdx
    r13 = v9743;

    // 0x14217b220: mov rcx, qword ptr [rbp - 0x30]
    rcx = v8927;

    // 0x14217b234: imul rdi, r12
    rdi = v9787;

    // 0x14217b258: imul rcx, rsi
    rcx = v9826;

    // 0x14217b25c: mov r8, rsi
    r8 = v9703;

    // 0x14217b283: mov r15, qword ptr [rbp - 0x20]
    r15 = v9054;

    // 0x14217b291: mov rsi, r10
    rsi = v9631;

    // 0x14217b294: add rdi, rdx
    rdi = v9896;

    // 0x14217b2a3: mov r10, qword ptr [rbp - 0xb0]
    r10 = v8877;

    // 0x14217b2aa: sub eax, r10d
    rax = t241;

    // 0x14217b2ad: add eax, 0x1cbdb2ec
    rax = t242;

    // 0x14217b2b2: imul eax, r8d
    rax = t242;

    // 0x14217b2b6: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8864;

    // 0x14217b2ba: sub ecx, r10d
    rcx = t243;

    // 0x14217b2bd: sub ecx, eax
    rcx = t244;

    // 0x14217b2bf: add eax, r10d
    rax = t245;

    // 0x14217b2c5: add ecx, eax
    rcx = t245;

    // 0x14217b2ee: mov r12, qword ptr [rbp - 0x10]
    r12 = v8849;

    // 0x14217b2f2: mov rax, r12
    rax = v10039;

    // 0x14217b2f5: xor rax, rdi
    rax = v10037;

    // 0x14217b2fc: mov rcx, rax
    rcx = v10050;

    // 0x14217b303: mov rdx, rax
    rdx = v10050;

    // 0x14217b327: mov r10, r12
    r10 = v10039;

    // 0x14217b32a: xor r10, rax
    r10 = v10096;

    // 0x14217b331: mov rcx, r10
    rcx = v10107;

    // 0x14217b338: mov r13, r10
    r13 = v10107;

    // 0x14217b35a: mov r15, r12
    r15 = v10039;

    // 0x14217b35d: xor r15, rax
    r15 = v10158;

    // 0x14217b364: mov rcx, r15
    rcx = v10169;

    // 0x14217b36b: mov r10, r15
    r10 = v10169;

    // 0x14217b3a8: or rdx, rcx
    rdx = v10200;

    // 0x14217b3b8: mov r10, r12
    r10 = v10039;

    // 0x14217b3bb: xor r10, rdx
    r10 = v10259;

    // 0x14217b3c2: mov rcx, r10
    rcx = v10270;

    // 0x14217b3c9: mov r15, r10
    r15 = v10270;

    // 0x14217b416: imul rsi, rcx
    rsi = v10081;

    // 0x14217b41d: mov r15, qword ptr [rbp - 0x60]
    r15 = v8966;

    // 0x14217b421: imul rax, r15
    rax = v10384;

    // 0x14217b456: mov rbx, qword ptr [rbp - 0x78]
    rbx = v9703;

    // 0x14217b45a: imul rsi, rbx
    rsi = v10419;

    // 0x14217b46e: mov rcx, rdi
    rcx = v10236;

    // 0x14217b47b: mov rdi, qword ptr [rbp - 0x28]
    rdi = v8706;

    // 0x14217b483: add rcx, rdx
    rcx = v10486;

    // 0x14217b4b7: imul rax, r15
    rax = v10547;

    // 0x14217b4db: imul rdx, rbx
    rdx = v10586;

    // 0x14217b4ec: mov r14, r11
    r14 = v8530;

    // 0x14217b51a: add rcx, rsi
    rcx = v10653;

    // 0x14217b52e: mov rsi, r12
    rsi = v10039;

    // 0x14217b531: xor rsi, rax
    rsi = v10684;

    // 0x14217b538: mov rcx, rsi
    rcx = v10695;

    // 0x14217b53f: mov rdx, rsi
    rdx = v10695;

    // 0x14217b553: mov r8, r12
    r8 = v10039;

    // 0x14217b556: mov r11, r12
    r11 = v10039;

    // 0x14217b559: xor r8, rdi
    r8 = v10724;

    // 0x14217b560: mov rcx, r8
    rcx = v10737;

    // 0x14217b567: mov r10, r8
    r10 = v10737;

    // 0x14217b599: mov rdi, r12
    rdi = v10039;

    // 0x14217b59c: xor rdi, rsi
    rdi = v10805;

    // 0x14217b5a3: mov rcx, rdi
    rcx = v10816;

    // 0x14217b5aa: mov r8, rdi
    r8 = v10816;

    // 0x14217b5d5: mov r8, r12
    r8 = v10039;

    // 0x14217b5d8: xor r8, rsi
    r8 = v10872;

    // 0x14217b5df: mov rcx, r8
    rcx = v10883;

    // 0x14217b5e6: mov r10, r8
    r10 = v10883;

    // 0x14217b61a: mov r8, r12
    r8 = v10039;

    // 0x14217b61d: xor r8, rdi
    r8 = v10955;

    // 0x14217b624: mov rcx, r8
    rcx = v10966;

    // 0x14217b62b: mov r10, r8
    r10 = v10966;

    // 0x14217b651: mov r10, rdx
    r10 = v11030;

    // 0x14217b65e: mov r8, r12
    r8 = v10039;

    // 0x14217b661: xor r8, rdi
    r8 = v11034;

    // 0x14217b668: mov rcx, r8
    rcx = v11045;

    // 0x14217b66f: mov rdx, r8
    rdx = v11045;

    // 0x14217b676: shr rdx, cl
    rdx = v11060;

    // 0x14217b683: mov r12, qword ptr [rbp - 0x18]
    r12 = v9747;

    // 0x14217b6a3: mov r8, r11
    r8 = v10728;

    // 0x14217b6a6: xor r8, rdi
    r8 = v11118;

    // 0x14217b6ad: mov rcx, r8
    rcx = v11129;

    // 0x14217b6b4: mov rsi, r8
    rsi = v11129;

    // 0x14217b6bb: shr rsi, cl
    rsi = v11144;

    // 0x14217b6d2: mov r8, r11
    r8 = v10728;

    // 0x14217b6d5: xor r8, rdi
    r8 = v11176;

    // 0x14217b6dc: mov rcx, r8
    rcx = v11187;

    // 0x14217b6e3: mov r9, r8
    r9 = v11187;

    // 0x14217b71e: mov r8, r11
    r8 = v10728;

    // 0x14217b721: xor r8, rdi
    r8 = v11259;

    // 0x14217b728: mov rcx, r8
    rcx = v11270;

    // 0x14217b72f: mov r9, r8
    r9 = v11270;

    // 0x14217b75f: mov r8, r15
    r8 = v10392;

    // 0x14217b765: mov rdi, rcx
    rdi = v11343;

    // 0x14217b776: mov r9, r11
    r9 = v10728;

    // 0x14217b779: xor r9, rdx
    r9 = v11363;

    // 0x14217b780: mov rcx, r9
    rcx = v11374;

    // 0x14217b787: mov rsi, r9
    rsi = v11374;

    // 0x14217b791: mov r10, qword ptr [rbp - 0x30]
    r10 = v10344;

    // 0x14217b7b4: sub rdx, rax
    rdx = v11452;

    // 0x14217b7b7: imul rdx, rdi
    rdx = v11454;

    // 0x14217b7bb: add rdx, rax
    rdx = v11462;

    // 0x14217b7be: mov rax, rsi
    rax = v11434;

    // 0x14217b7db: mov r15, qword ptr [rbp - 0x58]
    r15 = v8905;

    // 0x14217b7df: mov rsi, r15
    rsi = v11496;

    // 0x14217b7e2: xor rsi, rax
    rsi = v11494;

    // 0x14217b7e9: mov rcx, rsi
    rcx = v11507;

    // 0x14217b7f0: mov rdi, rsi
    rdi = v11507;

    // 0x14217b7fa: imul r13, r10
    r13 = v11486;

    // 0x14217b812: mov rsi, r15
    rsi = v11496;

    // 0x14217b815: mov r8, r15
    r8 = v11496;

    // 0x14217b818: xor rsi, rdx
    rsi = v11559;

    // 0x14217b81f: mov rcx, rsi
    rcx = v11572;

    // 0x14217b826: mov rax, rsi
    rax = v11572;

    // 0x14217b83a: mov r15, r14
    r15 = v10607;

    // 0x14217b857: imul r14, rcx
    r14 = v11647;

    // 0x14217b882: mov rdx, r8
    rdx = v11563;

    // 0x14217b885: xor r8, rdi
    r8 = v11695;

    // 0x14217b88c: mov rcx, r8
    rcx = v11706;

    // 0x14217b893: mov r9, r8
    r9 = v11706;

    // 0x14217b8ca: mov r9, rdx
    r9 = v11697;

    // 0x14217b8cd: mov rbx, rdx
    rbx = v11697;

    // 0x14217b8d0: xor r9, r8
    r9 = v11789;

    // 0x14217b8d7: mov rcx, r9
    rcx = v11802;

    // 0x14217b8de: mov r10, r9
    r10 = v11802;

    // 0x14217b8f2: mov r11, qword ptr [rbp - 0x40]
    r11 = v9910;

    // 0x14217b8f6: mov edx, dword ptr [rbp - 0x80]
    rdx = t245;

    // 0x14217b927: mov r10, rcx
    r10 = v11893;

    // 0x14217b938: mov rdi, rbx
    rdi = v11793;

    // 0x14217b93b: xor rdi, rsi
    rdi = v11913;

    // 0x14217b942: mov rcx, rdi
    rcx = v11924;

    // 0x14217b949: mov rdx, rdi
    rdx = v11924;

    // 0x14217b961: mov rsi, rdx
    rsi = v11964;

    // 0x14217b96a: mov r8, qword ptr [rbp - 0x48]
    r8 = v8810;

    // 0x14217b96e: mov rdi, r8
    rdi = v12000;

    // 0x14217b97b: xor rdi, r9
    rdi = t246;

    // 0x14217b97e: imul rdi, r9
    rdi = t247;

    // 0x14217b982: mov rcx, rdi
    rcx = v12013;

    // 0x14217b985: shr rcx, 0x3c
    rcx = t248;

    // 0x14217b989: mov rdx, rdi
    rdx = v12013;

    // 0x14217b98c: shr rdx, 0x20
    rdx = t249;

    // 0x14217b990: shr rdx, cl
    rdx = t250;

    // 0x14217b9a0: xor rdx, rdi
    rdx = t251;

    // 0x14217b9a3: imul rdx, r9
    rdx = t252;

    // 0x14217b9b1: mov r9, r8
    r9 = v12000;

    // 0x14217b9b4: xor r9, rdi
    r9 = t253;

    // 0x14217b9b7: imul r9, rdi
    r9 = t254;

    // 0x14217b9bb: mov rcx, r9
    rcx = v12074;

    // 0x14217b9be: shr rcx, 0x3c
    rcx = t255;

    // 0x14217b9c2: mov rsi, r9
    rsi = v12074;

    // 0x14217b9c5: shr rsi, 0x20
    rsi = t256;

    // 0x14217b9c9: shr rsi, cl
    rsi = t257;

    // 0x14217b9cc: xor rsi, r9
    rsi = t258;

    // 0x14217b9cf: imul rsi, rdi
    rsi = t259;

    // 0x14217b9d3: xor rsi, rdx
    rsi = t260;

    // 0x14217b9e0: mov r9, r8
    r9 = v12000;

    // 0x14217b9e3: xor r9, rdi
    r9 = t261;

    // 0x14217b9e6: imul r9, rdi
    r9 = t262;

    // 0x14217b9ea: mov rcx, r9
    rcx = v12132;

    // 0x14217b9ed: shr rcx, 0x3c
    rcx = t263;

    // 0x14217b9f1: mov rbx, r9
    rbx = v12132;

    // 0x14217b9f4: shr rbx, 0x20
    rbx = t264;

    // 0x14217b9f8: shr rbx, cl
    rbx = t265;

    // 0x14217ba05: xor rcx, rsi
    rcx = t266;

    // 0x14217ba08: xor rbx, r9
    rbx = t267;

    // 0x14217ba0b: imul rbx, rdi
    rbx = t268;

    // 0x14217ba0f: xor rbx, rdx
    rbx = t269;

    // 0x14217ba1c: xor rdi, rbx
    rdi = t270;

    // 0x14217ba1f: or rdi, rcx
    rdi = t271;

    // 0x14217ba2c: mov r9, r8
    r9 = v12000;

    // 0x14217ba2f: xor r9, rsi
    r9 = t272;

    // 0x14217ba32: imul r9, rsi
    r9 = t273;

    // 0x14217ba36: mov rcx, r9
    rcx = v12215;

    // 0x14217ba39: shr rcx, 0x3c
    rcx = t274;

    // 0x14217ba3d: mov rbx, r9
    rbx = v12215;

    // 0x14217ba40: shr rbx, 0x20
    rbx = t275;

    // 0x14217ba44: shr rbx, cl
    rbx = t276;

    // 0x14217ba47: xor rbx, r9
    rbx = t277;

    // 0x14217ba4a: imul rbx, rsi
    rbx = t278;

    // 0x14217ba4e: xor rbx, rdx
    rbx = t279;

    // 0x14217ba5b: xor rcx, rbx
    rcx = t280;

    // 0x14217ba65: mov r10, qword ptr [rbp - 0x28]
    r10 = v8706;

    // 0x14217ba6c: lea r9, [r14 + r11]
    r9 = v11655;

    // 0x14217ba8e: or rcx, rdi
    rcx = t281;

    // 0x14217ba91: sete r12b
    r12 = t282;

    // 0x14217ba9f: xor r8, rdi
    r8 = t283;

    // 0x14217baa2: imul r8, rdi
    r8 = t284;

    // 0x14217baa6: mov rcx, r8
    rcx = v12348;

    // 0x14217baa9: shr rcx, 0x3c
    rcx = t285;

    // 0x14217baad: mov rax, r8
    rax = v12348;

    // 0x14217bab0: shr rax, 0x20
    rax = t286;

    // 0x14217bab4: shr rax, cl
    rax = t287;

    // 0x14217bac1: mov rbx, qword ptr [rbp - 0x88]
    rbx = v10500;

    // 0x14217bac8: mov r15, qword ptr [rbp - 0xe8]
    r15 = v10665;

    // 0x14217bad6: xor rax, r8
    rax = t288;

    // 0x14217bad9: imul rax, rdi
    rax = t289;

    // 0x14217badd: xor rax, rdx
    rax = t290;

    // 0x14217bae7: sub rax, r13
    rax = t291;

    // 0x14217baea: sub rax, r14
    rax = t292;

    // 0x14217baed: sub rax, r11
    rax = v12438;

    // 0x14217baf0: sub rax, rsi
    rax = v12446;

    // 0x14217bafd: add rcx, rax
    rcx = t293;

    // 0x14217bb00: add r9, qword ptr [rbp - 0xc8]
    r9 = t294;

    // 0x14217bb07: add r9, rsi
    r9 = v12472;

    // 0x14217bb14: add rax, r9
    rax = t295;

    // 0x14217bb1b: add rax, rcx
    rax = v12490;

    // 0x14217bb22: mov r13, qword ptr [rbp - 0x38]
    r13 = v8743;

    // 0x14217bb26: mov rdx, qword ptr [rbp - 0x58]
    rdx = v8905;

    // 0x14217bb2a: sub r13, rdx
    r13 = v12521;

    // 0x14217bb2d: mov rdi, qword ptr [rbp - 0x50]
    rdi = v11089;

    // 0x14217bb31: mov rax, rdi
    rax = v12533;

    // 0x14217bb38: mov rcx, qword ptr [rbp - 0x68]
    rcx = v8864;

    // 0x14217bb3c: sub rcx, rdx
    rcx = v12541;

    // 0x14217bb3f: sub rcx, rax
    rcx = v12543;

    // 0x14217bb42: mov r10, qword ptr [rbp - 0x18]
    r10 = v11343;

    // 0x14217bb46: imul rcx, r10
    rcx = v12551;

    // 0x14217bb4a: add rcx, rax
    rcx = v12561;

    // 0x14217bb4d: add rdx, rcx
    rdx = v12565;

    // 0x14217bb50: sub r13, rcx
    r13 = t296;

    // 0x14217bb53: mov rax, r13
    rax = v12581;

    // 0x14217bb56: mov rbx, qword ptr [rbp - 0x30]
    rbx = v11405;

    // 0x14217bb5a: imul rax, rbx
    rax = v12589;

    // 0x14217bb5e: add rdx, rax
    rdx = t297;

    // 0x14217bb61: add rcx, rax
    rcx = t298;

    // 0x14217bb64: sub r13, rax
    r13 = t299;

    // 0x14217bb67: neg rcx
    rcx = t300;

    // 0x14217bb6a: mov rax, rcx
    rax = v12621;

    // 0x14217bb6d: mov r11, qword ptr [rbp - 0x20]
    r11 = v11627;

    // 0x14217bb71: imul rax, r11
    rax = v12629;

    // 0x14217bb75: add rdx, rax
    rdx = t301;

    // 0x14217bb78: sub r13, rax
    r13 = t302;

    // 0x14217bb7b: sub rcx, rax
    rcx = t303;

    // 0x14217bb7e: mov rax, r13
    rax = v12645;

    // 0x14217bb81: mov r8, qword ptr [rbp - 0x40]
    r8 = v11893;

    // 0x14217bb89: add rdx, rax
    rdx = v12637;

    // 0x14217bb8c: sub rcx, rax
    rcx = v12653;

    // 0x14217bb8f: sub r13, rax
    r13 = v12645;

    // 0x14217bb97: add rdx, rcx
    rdx = v12669;

    // 0x14217bb9a: mov rax, r13
    rax = v12685;

    // 0x14217bb9d: sub rax, rcx
    rax = v12705;

    // 0x14217bba4: add rax, rdx
    rax = v12697;

    // 0x14217bbb5: mov r14, qword ptr [rbp - 0xd0]
    r14 = v10607;

    // 0x14217bbc9: mov rax, qword ptr [rbp - 0xf8]
    rax = v8772;

    // 0x14217bbd0: imul r9, rax
    r9 = t304;

    // 0x14217bbd4: mov rsi, qword ptr [rbp - 0x70]
    rsi = v8562;

    // 0x14217bbdc: sub rax, rcx
    rax = t305;

    // 0x14217bbdf: or r10, rdi
    r10 = v12559;

    // 0x14217bbec: lea rdx, [rax + rdi]
    rdx = t306;

    // 0x14217bbf0: imul rdx, r10
    rdx = v12778;

    // 0x14217bbf4: add r15, rdx
    r15 = t307;

    // 0x14217bbf7: sub r9, r15
    r9 = t308;

    // 0x14217bbfa: sub r9, rsi
    r9 = t309;

    // 0x14217bbfd: add r9, rdi
    r9 = t310;

    // 0x14217bc00: imul r9, rbx
    r9 = v12808;

    // 0x14217bc04: mov r13, rbx
    r13 = v12591;

    // 0x14217bc14: sub rbx, r15
    rbx = t311;

    // 0x14217bc17: sub rbx, r9
    rbx = t312;

    // 0x14217bc24: add rsi, rbx
    rsi = t313;

    // 0x14217bc27: sub rax, rdx
    rax = t314;

    // 0x14217bc2a: sub rax, r9
    rax = t315;

    // 0x14217bc2d: imul rsi, r11
    rsi = v12849;

    // 0x14217bc31: sub rax, rsi
    rax = t316;

    // 0x14217bc34: add rax, rdi
    rax = t317;

    // 0x14217bc44: sub rdi, r15
    rdi = t318;

    // 0x14217bc47: mov rbx, rax
    rbx = v12885;

    // 0x14217bc4e: sub rdi, r9
    rdi = t319;

    // 0x14217bc51: sub rdi, rsi
    rdi = t320;

    // 0x14217bc54: sub rdi, rbx
    rdi = v12924;

    // 0x14217bc61: add r15, rdi
    r15 = t321;

    // 0x14217bc64: add rdx, rcx
    rdx = t322;

    // 0x14217bc67: add rdx, r9
    rdx = t323;

    // 0x14217bc6a: add rdx, rsi
    rdx = t324;

    // 0x14217bc6d: sub rax, rbx
    rax = v12885;

    // 0x14217bc70: add rdx, rbx
    rdx = v12966;

    // 0x14217bc73: mov rdi, qword ptr [rbp - 0x10]
    rdi = v12306;

    // 0x14217bc7b: sub rax, r15
    rax = v12974;

    // 0x14217bc7e: add rdx, r15
    rdx = v12982;

    // 0x14217bc8b: add rsi, rdx
    rsi = t325;

    // 0x14217bc96: add rsi, rax
    rsi = v13014;

    // 0x14217bca6: mov rdx, qword ptr [rbp - 0x108]
    rdx = v8797;

    // 0x14217bcbd: mov r9, qword ptr [rbp - 0xd8]
    r9 = v11864;

    // 0x14217bccb: or r12, rdi
    r12 = v12990;

    // 0x14217bcce: mov r11, r12
    r11 = v13083;

    // 0x14217bce5: mov r12, qword ptr [rbp - 0xa8]
    r12 = v7433;

    // 0x14217bcec: mov r9, qword ptr [rbp - 0x28]
    r9 = v12502;

    // 0x14217bcf4: mov r9, qword ptr [rbp - 0x38]
    r9 = v12719;

    // 0x14217bd1a: or rdx, r11
    rdx = v13090;

    // 0x14217bd21: add rsi, rax
    rsi = v13166;

    // 0x14217bd36: mov rsi, qword ptr [rbp - 0x110]
    rsi = v8825;

    // 0x14217bd3d: sub rsi, rcx
    rsi = t326;

    // 0x14217bd4a: add rax, rsi
    rax = t327;

    // 0x14217bd4d: or r10, r13
    r10 = v12769;

    // 0x14217bd50: mov rdi, r10
    rdi = v13249;

    // 0x14217bd53: imul rdi, rax
    rdi = v13241;

    // 0x14217bd64: add rcx, rdi
    rcx = t328;

    // 0x14217bd67: sub r9, rcx
    r9 = t329;

    // 0x14217bd74: add rsi, r9
    rsi = t330;

    // 0x14217bd77: mov r15, qword ptr [rbp - 0x20]
    r15 = v11627;

    // 0x14217bd7b: imul rsi, r15
    rsi = v13289;

    // 0x14217bd7f: add rdi, rsi
    rdi = t331;

    // 0x14217bd82: sub rax, rdi
    rax = t332;

    // 0x14217bd85: mov rdi, rax
    rdi = v13311;

    // 0x14217bd88: mov r8, qword ptr [rbp - 0x40]
    r8 = v11893;

    // 0x14217bd9d: sub r9, rcx
    r9 = t333;

    // 0x14217bda0: sub r9, rsi
    r9 = t334;

    // 0x14217bda3: sub r9, rdi
    r9 = v13344;

    // 0x14217bdb0: add r11, r9
    r11 = t335;

    // 0x14217bdb3: add rsi, rcx
    rsi = t336;

    // 0x14217bdb6: sub rax, rdi
    rax = v13311;

    // 0x14217bdb9: add rsi, rdi
    rsi = v13370;

    // 0x14217bdbc: mov r13, qword ptr [rbp - 0x10]
    r13 = v12306;

    // 0x14217bdc4: sub rax, r11
    rax = v13378;

    // 0x14217bdc7: add rsi, r11
    rsi = v13386;

    // 0x14217bdd4: add rcx, rsi
    rcx = t337;

    // 0x14217bdd7: mov r9, qword ptr [rbp - 0x48]
    r9 = v12394;

    // 0x14217bddf: add rcx, rax
    rcx = v13418;

    // 0x14217bdea: mov rdi, qword ptr [rbp - 0xf0]
    rdi = v9657;

    // 0x14217bdf1: imul r10, rdi
    r10 = v13451;

    // 0x14217bdf5: mov r11, qword ptr [rbp - 0x98]
    r11 = v9345;

    // 0x14217bdfc: mov rax, r11
    rax = v13457;

    // 0x14217be06: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v9366;

    // 0x14217be10: lea rsi, [r10 + rax]
    rsi = v13453;

    // 0x14217be14: sub rcx, rax
    rcx = v13475;

    // 0x14217be1a: mov rax, rdi
    rax = v13493;

    // 0x14217be21: mov r15, r8
    r15 = v13321;

    // 0x14217be24: sub rcx, rax
    rcx = v13485;

    // 0x14217be27: sub rdi, rax
    rdi = v13493;

    // 0x14217be31: add rsi, rax
    rsi = v13503;

    // 0x14217be38: mov rax, rdi
    rax = v13517;

    // 0x14217be3b: sub rax, rcx
    rax = v13545;

    // 0x14217be3e: add rsi, rcx
    rsi = v13541;

    // 0x14217be45: add rsi, rax
    rsi = v13563;

    // 0x14217be58: add rdx, qword ptr [rbp - 0x90]
    rdx = v9078;

    // 0x14217be67: mov rax, qword ptr [rbp - 0xa0]
    rax = v8890;

    // 0x14217be6e: mov rcx, qword ptr [rbp - 0x100]
    rcx = v9333;

    // 0x14217be75: sub rax, rcx
    rax = t338;

    // 0x14217be82: add rax, rdx
    rax = t339;

    // 0x14217be85: mov rsi, rax
    rsi = v13623;

    // 0x14217bea2: mov r13, qword ptr [rbp - 0x50]
    r13 = v11089;

    // 0x14217bebc: sub rax, r13
    rax = v13642;

    // 0x14217becc: mov rax, qword ptr [rbp - 0x80]
    rax = v11964;

    // 0x14217bee1: mov rax, qword ptr [rbp - 0x18]
    rax = v11343;

    // 0x14217bee5: imul r10, rax
    r10 = v13678;

    // 0x14217bef3: add rcx, r9
    rcx = v13712;

    // 0x14217bef6: imul rcx, rax
    rcx = v13714;

    // 0x14217befa: mov r14, rcx
    r14 = v13722;

    // 0x14217bf01: lea rax, [r10 + r13]
    rax = v13708;

    // 0x14217bf09: sub rsi, rax
    rsi = t340;

    // 0x14217bf0c: mov rbx, rsi
    rbx = v13752;

    // 0x14217bf0f: mov rdx, qword ptr [rbp - 0x30]
    rdx = v11405;

    // 0x14217bf13: imul rbx, rdx
    rbx = v13760;

    // 0x14217bf17: mov rax, r11
    rax = v13457;

    // 0x14217bf1a: sub rax, r13
    rax = v13768;

    // 0x14217bf20: sub rax, rbx
    rax = t341;

    // 0x14217bf23: mov rcx, qword ptr [rbp - 0x20]
    rcx = v11627;

    // 0x14217bf27: imul rax, rcx
    rax = v13786;

    // 0x14217bf32: lea r11, [rbx + rax]
    r11 = t342;

    // 0x14217bf3d: sub rsi, r11
    rsi = t343;

    // 0x14217bf47: mov r11, rsi
    r11 = v13824;

    // 0x14217bf56: mov r12, r15
    r12 = v13507;

    // 0x14217bf69: imul rax, rdx
    rax = v13876;

    // 0x14217bf81: imul r14, rcx
    r14 = v13909;

    // 0x14217bf99: or r12, rcx
    r12 = v13794;

    // 0x14217bf9c: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v8877;

    // 0x14217bfa3: imul rdx, rsi
    rdx = v13950;

    // 0x14217bfb1: imul rcx, rdx
    rcx = t344;

    // 0x14217bfbf: imul rax, rdx
    rax = t345;

    // 0x14217bfc3: add rcx, rsi
    rcx = t346;

    // 0x14217bfc6: mov rdx, rsi
    rdx = v13950;

    // 0x14217bfc9: mov rsi, qword ptr [rbp - 0x120]
    rsi = v9307;

    // 0x14217bfd0: sub rsi, rdx
    rsi = t347;

    // 0x14217bfdd: add rdx, rsi
    rdx = t348;

    // 0x14217bfe0: add rdx, rax
    rdx = t349;

    // 0x14217bfe3: imul rdx, r12
    rdx = v13998;

    // 0x14217bfe7: add rcx, rdx
    rcx = t350;

    // 0x14217bfea: sub rax, rdx
    rax = t351;

    // 0x14217bff2: add rax, rcx
    rax = v14010;

    // 0x14217bff5: mov r12, qword ptr [rbp - 0xa8]
    r12 = v7433;

    // 0x14217c004: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v9366;

    // 0x14217c00b: sub rcx, r13
    rcx = v14051;

    // 0x14217c011: sub rcx, rbx
    rcx = t352;

    // 0x14217c014: sub rcx, qword ptr [rbp - 0x98]
    rcx = t353;

    // 0x14217c01b: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v9422;

    // 0x14217c026: add rdx, qword ptr [rbp - 0x90]
    rdx = t354;

    // 0x14217c02d: sub rcx, r11
    rcx = v14077;

    // 0x14217c030: mov rax, qword ptr [rbp - 0xa0]
    rax = v13824;

    // 0x14217c037: sub rax, r11
    rax = v14111;

    // 0x14217c03a: add rdx, r11
    rdx = v14095;

    // 0x14217c03d: mov r10, qword ptr [rbp - 0x10]
    r10 = v12306;

    // 0x14217c045: sub rax, rcx
    rax = v14113;

    // 0x14217c048: add rdx, rcx
    rdx = v14121;

    // 0x14217c04b: mov r8, qword ptr [rbp - 0x48]
    r8 = v12394;

    // 0x14217c053: add rdx, rax
    rdx = v14143;

    // 0x14217c05e: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v8517;

    // 0x14217c065: mov rcx, qword ptr [rbp - 0x60]
    rcx = v11434;

    // 0x14217c069: add rcx, rdx
    rcx = t355;

    // 0x14217c06c: add rcx, qword ptr [rbp - 0x18]
    rcx = v14180;

    // 0x14217c07a: sub rax, rcx
    rax = t356;

    // 0x14217c07d: mov rsi, rcx
    rsi = v14188;

    // 0x14217c08a: add rcx, rsi
    rcx = t357;

    // 0x14217c091: add rcx, rax
    rcx = v14210;

    // 0x14217c0a6: add rax, rdx
    rax = t358;

    // 0x14217c0a9: add rax, qword ptr [rbp - 0x88]
    rax = t359;

    // 0x14217c0b8: sub r9, r15
    r9 = v13921;

    // 0x14217c0cc: sub r9, rax
    r9 = v14270;

    // 0x14217c0e0: add rdi, qword ptr [rbp - 0x70]
    rdi = v8562;

    // 0x14217c0ef: add rdi, r15
    rdi = v14338;

    // 0x14217c0f2: add rdi, rax
    rdi = v14346;

    // 0x14217c0f5: add rdi, rcx
    rdi = v14354;

    // 0x14217c105: add rax, qword ptr [rbp - 0x28]
    rax = t360;

    // 0x14217c110: pop rbp
    rbp = v8490;

    // 0x1404367d1: mov rsp, r12
    rsp = v14038;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13138;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13037;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v13201;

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
    r9 = v13432;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13567;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v13590;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = 0x0;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v7859;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v14030;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v14157;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1401c07e9: mov rdi, r9
    rdi = v14444;

    // 0x1401c07ec: mov rsi, r8
    rsi = v14420;

    // 0x1401c07f4: mov r15, rcx
    r15 = v14414;

    // 0x1401c07f7: mov eax, dword ptr [rsp + 0x140]
    rax = t245;

    // 0x1401c07fe: mov rbx, qword ptr [rsp + 0x158]
    rbx = v9125;

    // 0x1401c0810: movabs r10, 0xffffffffffff
    r10 = 0xffffffffffff;

    // 0x1401c0824: mov r8, rbx
    r8 = v14615;

    // 0x1401c0827: imul r8, rdx
    r8 = t361;

    // 0x1401c082b: mov r13, r8
    r13 = v14625;

    // 0x1401c082e: shr r13, 0x20
    r13 = t362;

    // 0x1401c0832: mov rcx, r8
    rcx = v14625;

    // 0x1401c0835: shr rcx, 0x3c
    rcx = t363;

    // 0x1401c0839: shr r13, cl
    r13 = t364;

    // 0x1401c083c: xor r13, r8
    r13 = t365;

    // 0x1401c083f: imul r13, rdx
    r13 = t366;

    // 0x1401c0843: xor r13, rbx
    r13 = t367;

    // 0x1401c0850: imul rcx, r13
    rcx = t368;

    // 0x1401c085e: xor r14, rcx
    r14 = t369;

    // 0x1401c0861: imul r14, rax
    r14 = t370;

    // 0x1401c086f: imul rax, r13
    rax = t371;

    // 0x1401c087a: neg rax
    rax = t372;

    // 0x1401c088b: imul rax, r13
    rax = t373;

    // 0x1401c0896: neg rax
    rax = t374;

    // 0x1401c0899: mov rdx, qword ptr [rdx + rax]
    rdx = 0x0;

    // 0x1401c08a7: imul rax, r13
    rax = t375;

    // 0x1401c08b5: xor rbp, rbx
    rbp = t376;

    // 0x1401c08b8: xor rbp, rax
    rbp = t377;

    // 0x1401c08bb: mov r9, rcx
    r9 = v14707;

    // 0x1401c08be: and r9, r10
    r9 = 0x0;

    // 0x1401c08c1: shr rcx, 0x30
    rcx = 0x0;

    // 0x1401c08c5: imul r12, r13
    r12 = t378;

    // 0x1401c08d0: sub rax, r12
    rax = t379;

    // 0x1401c08d3: mov r8, rbp
    r8 = v14742;

    // 0x1401c08d6: call rax
    rsp = 0x7fff001feed8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t380;
    *(uint8_t*)0x7fff001fee4e = t381;
    *(uint8_t*)0x7fff001fee4d = t382;
    *(uint8_t*)0x7fff001fee4c = t383;
    *(uint8_t*)0x7fff001fee4b = t384;
    *(uint8_t*)0x7fff001fee4a = t385;
    *(uint8_t*)0x7fff001fee49 = t386;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d068: movups xmmword ptr [rsp + 0x18], xmm2
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint8_t*)0x7fff001fee58 = 0x0;
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint128_t*)0x7fff001fee50 = 0x0;

    // 0x14038d06d: movups xmmword ptr [rsp + 0x28], xmm12
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint8_t*)0x7fff001fee68 = 0x0;
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint128_t*)0x7fff001fee60 = 0x0;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t387;
    *(uint8_t*)0x7fff001fee76 = t388;
    *(uint8_t*)0x7fff001fee75 = t389;
    *(uint8_t*)0x7fff001fee74 = t390;
    *(uint8_t*)0x7fff001fee73 = t391;
    *(uint8_t*)0x7fff001fee72 = t392;
    *(uint8_t*)0x7fff001fee71 = t393;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d078: movups xmmword ptr [rsp + 0x40], xmm9
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint8_t*)0x7fff001fee80 = 0x0;
    *(uint8_t*)0x7fff001fee7f = 0x0;
    *(uint8_t*)0x7fff001fee7e = 0x0;
    *(uint8_t*)0x7fff001fee7d = 0x0;
    *(uint8_t*)0x7fff001fee7c = 0x0;
    *(uint8_t*)0x7fff001fee7b = 0x0;
    *(uint8_t*)0x7fff001fee7a = 0x0;
    *(uint8_t*)0x7fff001fee79 = 0x0;
    *(uint128_t*)0x7fff001fee78 = 0x0;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t394;
    *(uint8_t*)0x7fff001fee96 = t395;
    *(uint8_t*)0x7fff001fee95 = t396;
    *(uint8_t*)0x7fff001fee94 = t397;
    *(uint8_t*)0x7fff001fee93 = t398;
    *(uint8_t*)0x7fff001fee92 = t399;
    *(uint8_t*)0x7fff001fee91 = t400;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d088: movups xmmword ptr [rsp + 0x60], xmm3
    *(uint8_t*)0x7fff001feea7 = 0x0;
    *(uint8_t*)0x7fff001feea6 = 0x0;
    *(uint8_t*)0x7fff001feea5 = 0x0;
    *(uint8_t*)0x7fff001feea4 = 0x0;
    *(uint8_t*)0x7fff001feea3 = 0x0;
    *(uint8_t*)0x7fff001feea2 = 0x0;
    *(uint8_t*)0x7fff001feea1 = 0x0;
    *(uint8_t*)0x7fff001feea0 = 0x0;
    *(uint8_t*)0x7fff001fee9f = 0x0;
    *(uint8_t*)0x7fff001fee9e = 0x0;
    *(uint8_t*)0x7fff001fee9d = 0x0;
    *(uint8_t*)0x7fff001fee9c = 0x0;
    *(uint8_t*)0x7fff001fee9b = 0x0;
    *(uint8_t*)0x7fff001fee9a = 0x0;
    *(uint8_t*)0x7fff001fee99 = 0x0;
    *(uint128_t*)0x7fff001fee98 = 0x0;

    // 0x14038d08d: movups xmmword ptr [rsp + 0x70], xmm8
    *(uint8_t*)0x7fff001feeb7 = 0x0;
    *(uint8_t*)0x7fff001feeb6 = 0x0;
    *(uint8_t*)0x7fff001feeb5 = 0x0;
    *(uint8_t*)0x7fff001feeb4 = 0x0;
    *(uint8_t*)0x7fff001feeb3 = 0x0;
    *(uint8_t*)0x7fff001feeb2 = 0x0;
    *(uint8_t*)0x7fff001feeb1 = 0x0;
    *(uint8_t*)0x7fff001feeb0 = 0x0;
    *(uint8_t*)0x7fff001feeaf = 0x0;
    *(uint8_t*)0x7fff001feeae = 0x0;
    *(uint8_t*)0x7fff001feead = 0x0;
    *(uint8_t*)0x7fff001feeac = 0x0;
    *(uint8_t*)0x7fff001feeab = 0x0;
    *(uint8_t*)0x7fff001feeaa = 0x0;
    *(uint8_t*)0x7fff001feea9 = 0x0;
    *(uint128_t*)0x7fff001feea8 = 0x0;

    // 0x14038d093: movups xmmword ptr [rsp + 0x80], xmm5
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

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t401;
    *(uint8_t*)0x7fff001feece = t402;
    *(uint8_t*)0x7fff001feecd = t403;
    *(uint8_t*)0x7fff001feecc = t404;
    *(uint8_t*)0x7fff001feecb = t405;
    *(uint8_t*)0x7fff001feeca = t406;
    *(uint8_t*)0x7fff001feec9 = t407;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0af: movups xmmword ptr [rsp + 0xa0], xmm15
    *(uint8_t*)0x7fff001feee7 = 0x0;
    *(uint8_t*)0x7fff001feee6 = 0x0;
    *(uint8_t*)0x7fff001feee5 = 0x0;
    *(uint8_t*)0x7fff001feee4 = 0x0;
    *(uint8_t*)0x7fff001feee3 = 0x0;
    *(uint8_t*)0x7fff001feee2 = 0x0;
    *(uint8_t*)0x7fff001feee1 = 0x0;
    *(uint8_t*)0x7fff001feee0 = 0x0;
    *(uint128_t*)0x7fff001feed8 = 0x0;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d0ca: movups xmmword ptr [rsp + 0xb8], xmm7
    *(uint8_t*)0x7fff001feeff = 0x0;
    *(uint8_t*)0x7fff001feefe = 0x0;
    *(uint8_t*)0x7fff001feefd = 0x0;
    *(uint8_t*)0x7fff001feefc = 0x0;
    *(uint8_t*)0x7fff001feefb = 0x0;
    *(uint8_t*)0x7fff001feefa = 0x0;
    *(uint8_t*)0x7fff001feef9 = 0x0;
    *(uint8_t*)0x7fff001feef8 = 0x0;
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint128_t*)0x7fff001feef0 = 0x0;

    // 0x14038d171: push rax
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t408;
    *(uint8_t*)0x7fff001fee26 = t409;
    *(uint8_t*)0x7fff001fee25 = t410;
    *(uint8_t*)0x7fff001fee24 = t411;
    *(uint8_t*)0x7fff001fee23 = t412;
    *(uint8_t*)0x7fff001fee22 = t413;
    *(uint8_t*)0x7fff001fee21 = t414;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0d7: movups xmmword ptr [rsp + 0xd0], xmm14
    *(uint8_t*)0x7fff001fef0f = 0x0;
    *(uint8_t*)0x7fff001fef0e = 0x0;
    *(uint8_t*)0x7fff001fef0d = 0x0;
    *(uint8_t*)0x7fff001fef0c = 0x0;
    *(uint8_t*)0x7fff001fef0b = 0x0;
    *(uint8_t*)0x7fff001fef0a = 0x0;
    *(uint8_t*)0x7fff001fef09 = 0x0;
    *(uint128_t*)0x7fff001fef08 = 0x0;

    // 0x14038d0e0: movups xmmword ptr [rsp + 0xe0], xmm6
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

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t415;
    *(uint8_t*)0x7fff001fef2e = t416;
    *(uint8_t*)0x7fff001fef2d = t417;
    *(uint8_t*)0x7fff001fef2c = t418;
    *(uint8_t*)0x7fff001fef2b = t419;
    *(uint8_t*)0x7fff001fef2a = t420;
    *(uint8_t*)0x7fff001fef29 = t421;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t422;
    *(uint8_t*)0x7fff001fef3e = t423;
    *(uint8_t*)0x7fff001fef3d = t424;
    *(uint8_t*)0x7fff001fef3c = t425;
    *(uint8_t*)0x7fff001fef3b = t426;
    *(uint8_t*)0x7fff001fef3a = t427;
    *(uint8_t*)0x7fff001fef39 = t428;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t429;
    *(uint8_t*)0x7fff001fef46 = t430;
    *(uint8_t*)0x7fff001fef45 = t431;
    *(uint8_t*)0x7fff001fef44 = t432;
    *(uint8_t*)0x7fff001fef43 = t433;
    *(uint8_t*)0x7fff001fef42 = t434;
    *(uint8_t*)0x7fff001fef41 = t435;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = 0x0;

    // 0x14038d110: movups xmmword ptr [rsp + 0x118], xmm11
    *(uint8_t*)0x7fff001fef5f = 0x0;
    *(uint8_t*)0x7fff001fef5e = 0x0;
    *(uint8_t*)0x7fff001fef5d = 0x0;
    *(uint8_t*)0x7fff001fef5c = 0x0;
    *(uint8_t*)0x7fff001fef5b = 0x0;
    *(uint8_t*)0x7fff001fef5a = 0x0;
    *(uint8_t*)0x7fff001fef59 = 0x0;
    *(uint8_t*)0x7fff001fef58 = 0x0;
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t436;
    *(uint8_t*)0x7fff001fef66 = t437;
    *(uint8_t*)0x7fff001fef65 = t438;
    *(uint8_t*)0x7fff001fef64 = t439;
    *(uint8_t*)0x7fff001fef63 = t440;
    *(uint8_t*)0x7fff001fef62 = t441;
    *(uint8_t*)0x7fff001fef61 = t442;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = 0x0;

    // 0x14038d129: movups xmmword ptr [rsp + 0x138], xmm4
    *(uint8_t*)0x7fff001fef7f = 0x0;
    *(uint8_t*)0x7fff001fef7e = 0x0;
    *(uint8_t*)0x7fff001fef7d = 0x0;
    *(uint8_t*)0x7fff001fef7c = 0x0;
    *(uint8_t*)0x7fff001fef7b = 0x0;
    *(uint8_t*)0x7fff001fef7a = 0x0;
    *(uint8_t*)0x7fff001fef79 = 0x0;
    *(uint8_t*)0x7fff001fef78 = 0x0;
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint128_t*)0x7fff001fef70 = 0x0;

    // 0x14038d131: movups xmmword ptr [rsp + 0x148], xmm10
    *(uint8_t*)0x7fff001fef8f = 0x0;
    *(uint8_t*)0x7fff001fef8e = 0x0;
    *(uint8_t*)0x7fff001fef8d = 0x0;
    *(uint8_t*)0x7fff001fef8c = 0x0;
    *(uint8_t*)0x7fff001fef8b = 0x0;
    *(uint8_t*)0x7fff001fef8a = 0x0;
    *(uint8_t*)0x7fff001fef89 = 0x0;
    *(uint8_t*)0x7fff001fef88 = 0x0;
    *(uint8_t*)0x7fff001fef87 = 0x0;
    *(uint8_t*)0x7fff001fef86 = 0x0;
    *(uint8_t*)0x7fff001fef85 = 0x0;
    *(uint8_t*)0x7fff001fef84 = 0x0;
    *(uint8_t*)0x7fff001fef83 = 0x0;
    *(uint8_t*)0x7fff001fef82 = 0x0;
    *(uint8_t*)0x7fff001fef81 = 0x0;
    *(uint128_t*)0x7fff001fef80 = 0x0;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t443;
    *(uint8_t*)0x7fff001fef96 = t444;
    *(uint8_t*)0x7fff001fef95 = t445;
    *(uint8_t*)0x7fff001fef94 = t446;
    *(uint8_t*)0x7fff001fef93 = t447;
    *(uint8_t*)0x7fff001fef92 = t448;
    *(uint8_t*)0x7fff001fef91 = t449;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t450;
    *(uint8_t*)0x7fff001fef9e = t451;
    *(uint8_t*)0x7fff001fef9d = t452;
    *(uint8_t*)0x7fff001fef9c = t453;
    *(uint8_t*)0x7fff001fef9b = t454;
    *(uint8_t*)0x7fff001fef9a = t455;
    *(uint8_t*)0x7fff001fef99 = t456;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint8_t*)0x7fff001fefa8 = 0x0;
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t457;
    *(uint8_t*)0x7fff001fefb6 = t458;
    *(uint8_t*)0x7fff001fefb5 = t459;
    *(uint8_t*)0x7fff001fefb4 = t460;
    *(uint8_t*)0x7fff001fefb3 = t461;
    *(uint8_t*)0x7fff001fefb2 = t462;
    *(uint8_t*)0x7fff001fefb1 = t463;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint128_t*)0x7fff001fefb8 = 0x0;

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1404728c9: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14008cb0a: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14008cb1b: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1412d2bdc: push rbp
    *(uint8_t*)0x7fff001fee37 = t436;
    *(uint8_t*)0x7fff001fee36 = t437;
    *(uint8_t*)0x7fff001fee35 = t438;
    *(uint8_t*)0x7fff001fee34 = t439;
    *(uint8_t*)0x7fff001fee33 = t440;
    *(uint8_t*)0x7fff001fee32 = t441;
    *(uint8_t*)0x7fff001fee31 = t442;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1412d2c01: cmp r15, rax
    *(bytes<0>*)<sym> = 0x45508d3516a3851f;

    // 0x1412d2c14: cmp r15, rax
    *(bytes<0>*)<sym> = 0x45508d3516a38520;

    // 0x1412d2c1a: mov qword ptr [rbp - 0x28], rdx
    *(uint64_t*)0x7fff001fee08 = v2827;

    // 0x1412d2c37: mov qword ptr [rbp - 0x78], r10
    *(uint64_t*)0x7fff001fedb8 = v2792;

    // 0x1412d2c50: mov qword ptr [rbp - 0x70], rsi
    *(uint64_t*)0x7fff001fedc0 = v2840;

    // 0x1412d2cdf: mov qword ptr [rbp - 0x60], rbx
    *(uint64_t*)0x7fff001fedd0 = v2901;

    // 0x1412d2d02: mov qword ptr [rbp - 0x58], r14
    *(uint64_t*)0x7fff001fedd8 = v3018;

    // 0x1412d2d64: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1412d2d88: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v3220;

    // 0x1412d2da3: cmp r15, rdx
    *(bytes<0>*)<sym> = 0xf297fa0c16ab6dc4;

    // 0x1412d2dad: mov qword ptr [rbp - 0x30], rsi
    *(uint64_t*)0x7fff001fee00 = v3291;

    // 0x1412d2dde: mov qword ptr [rbp - 0x118], rdi
    *(uint64_t*)0x7fff001fed18 = v3355;

    // 0x1412d2dfb: mov qword ptr [rbp - 0x128], rdx
    *(uint8_t*)0x7fff001fed0f = t464;
    *(uint8_t*)0x7fff001fed0e = t465;
    *(uint8_t*)0x7fff001fed0d = t466;
    *(uint8_t*)0x7fff001fed0c = t467;
    *(uint8_t*)0x7fff001fed0b = t468;
    *(uint8_t*)0x7fff001fed0a = t469;
    *(uint8_t*)0x7fff001fed09 = t470;
    *(uint64_t*)0x7fff001fed08 = v3374;

    // 0x1412d2e06: mov qword ptr [rbp - 0x90], rdx
    *(uint64_t*)0x7fff001feda0 = v3393;

    // 0x1412d2e12: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t471;
    *(uint8_t*)0x7fff001fed76 = t472;
    *(uint8_t*)0x7fff001fed75 = t473;
    *(uint8_t*)0x7fff001fed74 = t474;
    *(uint8_t*)0x7fff001fed73 = t475;
    *(uint8_t*)0x7fff001fed72 = t476;
    *(uint8_t*)0x7fff001fed71 = t477;
    *(uint64_t*)0x7fff001fed70 = v3406;

    // 0x1412d2e1e: mov qword ptr [rbp - 0xd0], rax
    *(uint8_t*)0x7fff001fed67 = t478;
    *(uint8_t*)0x7fff001fed66 = t479;
    *(uint8_t*)0x7fff001fed65 = t480;
    *(uint8_t*)0x7fff001fed64 = t481;
    *(uint8_t*)0x7fff001fed63 = t482;
    *(uint8_t*)0x7fff001fed62 = t483;
    *(uint8_t*)0x7fff001fed61 = t484;
    *(uint64_t*)0x7fff001fed60 = v3419;

    // 0x1412d2e3d: mov qword ptr [rbp - 0x100], rax
    *(uint8_t*)0x7fff001fed37 = t485;
    *(uint8_t*)0x7fff001fed36 = t486;
    *(uint8_t*)0x7fff001fed35 = t487;
    *(uint8_t*)0x7fff001fed34 = t488;
    *(uint8_t*)0x7fff001fed33 = t489;
    *(uint8_t*)0x7fff001fed32 = t490;
    *(uint8_t*)0x7fff001fed31 = t491;
    *(uint64_t*)0x7fff001fed30 = v3436;

    // 0x1412d2e54: mov qword ptr [rbp - 0x110], rdi
    *(uint8_t*)0x7fff001fed27 = t492;
    *(uint8_t*)0x7fff001fed26 = t493;
    *(uint8_t*)0x7fff001fed25 = t494;
    *(uint8_t*)0x7fff001fed24 = t495;
    *(uint8_t*)0x7fff001fed23 = t496;
    *(uint8_t*)0x7fff001fed22 = t497;
    *(uint8_t*)0x7fff001fed21 = t498;
    *(uint64_t*)0x7fff001fed20 = v3451;

    // 0x1412d2e63: mov qword ptr [rbp - 0x120], rdi
    *(uint8_t*)0x7fff001fed17 = t499;
    *(uint8_t*)0x7fff001fed16 = t500;
    *(uint8_t*)0x7fff001fed15 = t501;
    *(uint8_t*)0x7fff001fed14 = t502;
    *(uint8_t*)0x7fff001fed13 = t503;
    *(uint8_t*)0x7fff001fed12 = t504;
    *(uint8_t*)0x7fff001fed11 = t505;
    *(uint64_t*)0x7fff001fed10 = v3464;

    // 0x1412d2e6e: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3477;

    // 0x1412d2e89: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v3434;

    // 0x1412d2e90: mov qword ptr [rbp - 0x18], rsi
    *(uint64_t*)0x7fff001fee18 = v3514;

    // 0x1412d2ef8: mov qword ptr [rbp - 0x38], rbx
    *(uint8_t*)0x7fff001fedff = t506;
    *(uint8_t*)0x7fff001fedfe = t507;
    *(uint8_t*)0x7fff001fedfd = t508;
    *(uint8_t*)0x7fff001fedfc = t509;
    *(uint8_t*)0x7fff001fedfb = t510;
    *(uint8_t*)0x7fff001fedfa = t511;
    *(uint8_t*)0x7fff001fedf9 = t512;
    *(uint64_t*)0x7fff001fedf8 = v3432;

    // 0x1412d2f0d: and r11d, ebx
    *(bytes<0>*)<sym> = t513;

    // 0x1412d2f2e: mov qword ptr [rbp - 0xe8], r12
    *(uint64_t*)0x7fff001fed48 = v2673;

    // 0x1412d2f3f: mov qword ptr [rbp - 0xf8], rcx
    *(uint8_t*)0x7fff001fed3f = t514;
    *(uint8_t*)0x7fff001fed3e = t515;
    *(uint8_t*)0x7fff001fed3d = t516;
    *(uint8_t*)0x7fff001fed3c = t517;
    *(uint8_t*)0x7fff001fed3b = t518;
    *(uint8_t*)0x7fff001fed3a = t519;
    *(uint8_t*)0x7fff001fed39 = t520;
    *(uint64_t*)0x7fff001fed38 = v3632;

    // 0x1412d2f4a: cmp r10, r14
    *(bytes<0>*)<sym> = t521;

    // 0x1412d2f4d: adc r13d, r12d
    *(bytes<0>*)<sym> = t522;

    // 0x1412d2f53: cmp r10, r9
    *(bytes<0>*)<sym> = t523;

    // 0x1412d2f56: sbb r13d, r11d
    *(bytes<0>*)<sym> = t524;

    // 0x1412d2f60: mov qword ptr [rbp - 0xf0], r13
    *(uint8_t*)0x7fff001fed47 = t525;
    *(uint8_t*)0x7fff001fed46 = t526;
    *(uint8_t*)0x7fff001fed45 = t527;
    *(uint8_t*)0x7fff001fed44 = t528;
    *(uint8_t*)0x7fff001fed43 = t529;
    *(uint8_t*)0x7fff001fed42 = t530;
    *(uint8_t*)0x7fff001fed41 = t531;
    *(uint64_t*)0x7fff001fed40 = v3818;

    // 0x1412d2f74: mov qword ptr [r8 + rsi], rcx
    *(uint8_t*)0x7fff001fed07 = t532;
    *(uint8_t*)0x7fff001fed06 = t533;
    *(uint8_t*)0x7fff001fed05 = t534;
    *(uint8_t*)0x7fff001fed04 = t535;
    *(uint8_t*)0x7fff001fed03 = t536;
    *(uint8_t*)0x7fff001fed02 = t537;
    *(uint8_t*)0x7fff001fed01 = t538;
    *(uint64_t*)0x7fff001fed00 = v3850;

    // 0x1412d2ff8: mov qword ptr [rbp - 0x108], rsi
    *(uint64_t*)0x7fff001fed28 = v3984;

    // 0x1412d3002: mov qword ptr [rbp - 0xc8], r10
    *(uint64_t*)0x7fff001fed68 = v3975;

    // 0x1412d3016: mov qword ptr [rbp - 0xd8], rax
    *(uint64_t*)0x7fff001fed58 = v4023;

    // 0x1412d3042: mov qword ptr [rbp - 0xe0], rax
    *(uint64_t*)0x7fff001fed50 = v4066;

    // 0x1412d304c: mov qword ptr [r9 + r8], rsi
    *(uint64_t*)0x7fff001fed00 = v4085;

    // 0x1412d30b2: mov qword ptr [r10 + r9], rsi
    *(uint64_t*)0x7fff001fed00 = v4085;

    // 0x1412d3107: mov qword ptr [rbp - 0x40], rdx
    *(uint64_t*)0x7fff001fedf0 = v4307;

    // 0x1412d321e: mov qword ptr [rbp - 0x18], rax
    *(uint64_t*)0x7fff001fee18 = v4627;

    // 0x1412d328e: mov qword ptr [rbp - 0x88], rbx
    *(uint64_t*)0x7fff001feda8 = v4415;

    // 0x1412d32d1: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t539;
    *(uint8_t*)0x7fff001fee26 = t540;
    *(uint8_t*)0x7fff001fee25 = t541;
    *(uint8_t*)0x7fff001fee24 = t542;
    *(uint8_t*)0x7fff001fee23 = t543;
    *(uint8_t*)0x7fff001fee22 = t544;
    *(uint8_t*)0x7fff001fee21 = t545;
    *(uint64_t*)0x7fff001fee20 = v4828;

    // 0x1412d333c: mov qword ptr [rbp - 0x68], r15
    *(uint64_t*)0x7fff001fedc8 = v2794;

    // 0x1412d336c: mov qword ptr [rbp - 0x50], rax
    *(uint64_t*)0x7fff001fede0 = v5008;

    // 0x1412d33a6: mov dword ptr [rsi + rax], r9d
    *(uint32_t*)0x7fff001fed00 = 0x493e0;

    // 0x1412d33c0: cmp r12, rax
    *(bytes<0>*)<sym> = t546;

    // 0x1412d33f2: and r9d, ebx
    *(bytes<0>*)<sym> = t547;

    // 0x1412d33f8: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t548;
    *(uint8_t*)0x7fff001fedb6 = t549;
    *(uint8_t*)0x7fff001fedb5 = t550;
    *(uint8_t*)0x7fff001fedb4 = t551;
    *(uint8_t*)0x7fff001fedb3 = t552;
    *(uint8_t*)0x7fff001fedb2 = t553;
    *(uint8_t*)0x7fff001fedb1 = t554;
    *(uint64_t*)0x7fff001fedb0 = v5170;

    // 0x1412d3442: mov qword ptr [rbp - 0xb0], rcx
    *(uint64_t*)0x7fff001fed80 = v5261;

    // 0x1412d3488: mov qword ptr [rbp - 0xa8], rsi
    *(uint64_t*)0x7fff001fed88 = v5343;

    // 0x1412d3497: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = t555;
    *(uint8_t*)0x7fff001fee26 = t556;
    *(uint8_t*)0x7fff001fee25 = t557;
    *(uint8_t*)0x7fff001fee24 = t558;
    *(uint8_t*)0x7fff001fee23 = t559;
    *(uint8_t*)0x7fff001fee22 = t560;
    *(uint8_t*)0x7fff001fee21 = t561;
    *(uint64_t*)0x7fff001fee20 = v5363;

    // 0x1412d34a5: mov qword ptr [rbp - 0x40], rcx
    *(uint64_t*)0x7fff001fedf0 = v5382;

    // 0x1412d34f9: mov qword ptr [rcx + r13], rdx
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x1;
    *(uint8_t*)0x7fff001fed03 = 0x40;
    *(uint8_t*)0x7fff001fed02 = 0x1c;
    *(uint8_t*)0x7fff001fed01 = 0x7;
    *(uint64_t*)0x7fff001fed00 = v5475;

    // 0x1412d351c: mov qword ptr [rbp - 0xa0], rdx
    *(uint64_t*)0x7fff001fed90 = v5519;

    // 0x1412d3533: mov qword ptr [rbp - 0x18], rdx
    *(uint64_t*)0x7fff001fee18 = v5543;

    // 0x1412d3566: mov qword ptr [rbp - 0xb8], r9
    *(uint64_t*)0x7fff001fed78 = v5614;

    // 0x1412d3587: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v5654;

    // 0x1412d35bc: mov qword ptr [rbp - 0x28], rdi
    *(uint64_t*)0x7fff001fee08 = v5723;

    // 0x1412d35e3: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = t562;
    *(uint8_t*)0x7fff001fed9e = t563;
    *(uint8_t*)0x7fff001fed9d = t564;
    *(uint8_t*)0x7fff001fed9c = t565;
    *(uint8_t*)0x7fff001fed9b = t566;
    *(uint8_t*)0x7fff001fed9a = t567;
    *(uint8_t*)0x7fff001fed99 = t568;
    *(uint64_t*)0x7fff001fed98 = v5777;

    // 0x1412d3668: mov qword ptr [rbp - 0x60], rcx
    *(uint64_t*)0x7fff001fedd0 = v5933;

    // 0x1412d367f: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x6cd4088354dcc94f;

    // 0x1412d36c5: cmp r12, rcx
    *(bytes<0>*)<sym> = 0xce8e66ecd18b0014;

    // 0x1412d3701: cmp r12, rcx
    *(bytes<0>*)<sym> = 0x59b03b037b5580a2;

    // 0x1412d3739: mov qword ptr [rbp - 0x58], r12
    *(uint64_t*)0x7fff001fedd8 = v6181;

    // 0x1412d3747: mov qword ptr [rbp - 0x30], r15
    *(uint64_t*)0x7fff001fee00 = v6210;

    // 0x1412d379a: mov qword ptr [rbp - 0x10], rcx
    *(uint8_t*)0x7fff001fee27 = t569;
    *(uint8_t*)0x7fff001fee26 = t570;
    *(uint8_t*)0x7fff001fee25 = t571;
    *(uint8_t*)0x7fff001fee24 = t572;
    *(uint8_t*)0x7fff001fee23 = t573;
    *(uint8_t*)0x7fff001fee22 = t574;
    *(uint8_t*)0x7fff001fee21 = t575;
    *(uint64_t*)0x7fff001fee20 = v6336;

    // 0x1412d37a7: mov eax, r8d
    *(bytes<0>*)<sym> = t576;

    // 0x1412d37aa: and eax, ecx
    *(bytes<0>*)<sym> = t577;

    // 0x1412d37ac: add eax, eax
    *(bytes<0>*)<sym> = t578;

    // 0x1412d37ae: lea edx, [r8 + rcx]
    *(bytes<0>*)<sym> = t579;

    // 0x1412d37b8: and edx, r12d
    *(bytes<0>*)<sym> = t580;

    // 0x1412d37bb: neg eax
    *(bytes<0>*)<sym> = t581;

    // 0x1412d37bd: lea r9d, [r8 + rax]
    *(bytes<0>*)<sym> = t582;

    // 0x1412d37c1: add r9d, 0xcfac7
    *(bytes<0>*)<sym> = t583;

    // 0x1412d37c8: and r9d, r12d
    *(bytes<0>*)<sym> = t584;

    // 0x1412d37d9: and r14d, 0x10d91e
    *(bytes<0>*)<sym> = t585;

    // 0x1412d37e3: cmp edx, ecx
    *(bytes<0>*)<sym> = t586;

    // 0x1412d37ec: cmp r9d, edx
    *(bytes<0>*)<sym> = t587;

    // 0x1412d37f3: add eax, r10d
    *(bytes<0>*)<sym> = t588;

    // 0x1412d37f6: mov dword ptr [rbp - 0x50], r10d
    *(uint32_t*)0x7fff001fede0 = t589;

    // 0x1412d37ff: lea esi, [rax + rcx]
    *(bytes<0>*)<sym> = t590;

    // 0x1412d3804: sub esi, r14d
    *(bytes<0>*)<sym> = t591;

    // 0x1412d3807: sub esi, r13d
    *(bytes<0>*)<sym> = t592;

    // 0x1412d3813: and edx, r12d
    *(bytes<0>*)<sym> = t593;

    // 0x1412d3816: and ebx, r12d
    *(bytes<0>*)<sym> = t594;

    // 0x1412d3827: and r15d, 0x1dd8cb
    *(bytes<0>*)<sym> = t595;

    // 0x1412d3830: cmp edx, ecx
    *(bytes<0>*)<sym> = t596;

    // 0x1412d3839: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t597;

    // 0x1412d3842: mov ecx, r11d
    *(bytes<0>*)<sym> = t598;

    // 0x1412d3845: and ecx, r10d
    *(bytes<0>*)<sym> = t599;

    // 0x1412d3848: or ecx, edi
    *(bytes<0>*)<sym> = t600;

    // 0x1412d384d: cmp ebx, edx
    *(bytes<0>*)<sym> = t601;

    // 0x1412d3853: or r14d, r13d
    *(bytes<0>*)<sym> = t602;

    // 0x1412d3856: neg r14d
    *(bytes<0>*)<sym> = t603;

    // 0x1412d385b: test r14d, 0x1fffff
    *(bytes<0>*)<sym> = t604;

    // 0x1412d3865: add ecx, esi
    *(bytes<0>*)<sym> = t605;

    // 0x1412d3874: mov r9d, edx
    *(bytes<0>*)<sym> = t606;

    // 0x1412d3877: and r9d, r13d
    *(bytes<0>*)<sym> = t607;

    // 0x1412d387a: or r9d, r10d
    *(bytes<0>*)<sym> = t608;

    // 0x1412d3882: lea eax, [rcx + rbx]
    *(bytes<0>*)<sym> = t609;

    // 0x1412d3887: and esi, r12d
    *(bytes<0>*)<sym> = t610;

    // 0x1412d388a: sub eax, r15d
    *(bytes<0>*)<sym> = t611;

    // 0x1412d388d: sub eax, r9d
    *(bytes<0>*)<sym> = t612;

    // 0x1412d3890: and r12d, eax
    *(bytes<0>*)<sym> = t613;

    // 0x1412d38a5: xor r8d, eax
    *(bytes<0>*)<sym> = t614;

    // 0x1412d38af: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t615;

    // 0x1412d38bb: cmp esi, ebx
    *(bytes<0>*)<sym> = t616;

    // 0x1412d38cb: add r9d, r15d
    *(bytes<0>*)<sym> = t617;

    // 0x1412d38ce: neg r9d
    *(bytes<0>*)<sym> = t618;

    // 0x1412d38d1: test r9d, 0x1fffff
    *(bytes<0>*)<sym> = t619;

    // 0x1412d38de: cmp r12d, esi
    *(bytes<0>*)<sym> = t620;

    // 0x1412d38e8: movzx eax, dl
    *(bytes<0>*)<sym> = t621;
    *(bytes<0>*)<sym> = t622;

    // 0x1412d394f: mov qword ptr [rbp - 0x38], rdx
    *(uint64_t*)0x7fff001fedf8 = v7042;

    // 0x1412d3999: mov qword ptr [rbp - 0x48], rax
    *(uint8_t*)0x7fff001fedef = t623;
    *(uint8_t*)0x7fff001fedee = t624;
    *(uint8_t*)0x7fff001feded = t625;
    *(uint8_t*)0x7fff001fedec = t626;
    *(uint8_t*)0x7fff001fedeb = t627;
    *(uint8_t*)0x7fff001fedea = t628;
    *(uint8_t*)0x7fff001fede9 = t629;
    *(uint64_t*)0x7fff001fede8 = v7149;

    // 0x1412d3a91: mov qword ptr [r12], rbx
    *(uint8_t*)0x7fff001fee47 = t630;
    *(uint8_t*)0x7fff001fee46 = t631;
    *(uint8_t*)0x7fff001fee45 = t632;
    *(uint8_t*)0x7fff001fee44 = t633;
    *(uint8_t*)0x7fff001fee43 = t634;
    *(uint8_t*)0x7fff001fee42 = t635;
    *(uint8_t*)0x7fff001fee41 = t636;
    *(uint64_t*)0x7fff001fee40 = v7435;

    // 0x1412d3a95: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t637;
    *(uint8_t*)0x7fff001fee4e = t638;
    *(uint8_t*)0x7fff001fee4d = t639;
    *(uint8_t*)0x7fff001fee4c = t640;
    *(uint8_t*)0x7fff001fee4b = t641;
    *(uint8_t*)0x7fff001fee4a = t642;
    *(uint8_t*)0x7fff001fee49 = t643;
    *(uint64_t*)0x7fff001fee48 = v7120;

    // 0x1412d3a9a: mov qword ptr [r12 + 0x30], rdi
    *(uint8_t*)0x7fff001fee77 = t644;
    *(uint8_t*)0x7fff001fee76 = t645;
    *(uint8_t*)0x7fff001fee75 = t646;
    *(uint8_t*)0x7fff001fee74 = t647;
    *(uint8_t*)0x7fff001fee73 = t648;
    *(uint8_t*)0x7fff001fee72 = t649;
    *(uint8_t*)0x7fff001fee71 = t650;
    *(uint64_t*)0x7fff001fee70 = v7367;

    // 0x1412d3afb: mov qword ptr [r12 + 0xe8], r9
    *(uint8_t*)0x7fff001fef2f = t651;
    *(uint8_t*)0x7fff001fef2e = t652;
    *(uint8_t*)0x7fff001fef2d = t653;
    *(uint8_t*)0x7fff001fef2c = t654;
    *(uint8_t*)0x7fff001fef2b = t655;
    *(uint8_t*)0x7fff001fef2a = t656;
    *(uint8_t*)0x7fff001fef29 = t657;
    *(uint64_t*)0x7fff001fef28 = v7588;

    // 0x1412d3b4a: mov qword ptr [r12 + 0xf0], rax
    *(uint64_t*)0x7fff001fef30 = v7685;

    // 0x1412d3ba3: mov qword ptr [r12 + 0x100], rcx
    *(uint8_t*)0x7fff001fef47 = t658;
    *(uint8_t*)0x7fff001fef46 = t659;
    *(uint8_t*)0x7fff001fef45 = t660;
    *(uint8_t*)0x7fff001fef44 = t661;
    *(uint8_t*)0x7fff001fef43 = t662;
    *(uint8_t*)0x7fff001fef42 = t663;
    *(uint8_t*)0x7fff001fef41 = t664;
    *(uint64_t*)0x7fff001fef40 = v7796;

    // 0x1412d3bcb: mov qword ptr [r12 + 0x150], r9
    *(uint8_t*)0x7fff001fef97 = t665;
    *(uint8_t*)0x7fff001fef96 = t666;
    *(uint8_t*)0x7fff001fef95 = t667;
    *(uint8_t*)0x7fff001fef94 = t668;
    *(uint8_t*)0x7fff001fef93 = t669;
    *(uint8_t*)0x7fff001fef92 = t670;
    *(uint8_t*)0x7fff001fef91 = t671;
    *(uint64_t*)0x7fff001fef90 = v7859;

    // 0x1412d3c00: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t672;
    *(uint8_t*)0x7fff001fef9e = t673;
    *(uint8_t*)0x7fff001fef9d = t674;
    *(uint8_t*)0x7fff001fef9c = t675;
    *(uint8_t*)0x7fff001fef9b = t676;
    *(uint8_t*)0x7fff001fef9a = t677;
    *(uint8_t*)0x7fff001fef99 = t678;
    *(uint64_t*)0x7fff001fef98 = v7918;

    // 0x1412d3ca0: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t679;
    *(uint8_t*)0x7fff001fefb6 = t680;
    *(uint8_t*)0x7fff001fefb5 = t681;
    *(uint8_t*)0x7fff001fefb4 = t682;
    *(uint8_t*)0x7fff001fefb3 = t683;
    *(uint8_t*)0x7fff001fefb2 = t684;
    *(uint8_t*)0x7fff001fefb1 = t685;
    *(uint64_t*)0x7fff001fefb0 = v8120;

    // 0x1412d3d0d: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v8237;

    // 0x14217adb2: push rbp
    *(uint8_t*)0x7fff001fee37 = t686;
    *(uint8_t*)0x7fff001fee36 = t687;
    *(uint8_t*)0x7fff001fee35 = t688;
    *(uint8_t*)0x7fff001fee34 = t689;
    *(uint8_t*)0x7fff001fee33 = t690;
    *(uint8_t*)0x7fff001fee32 = t691;
    *(uint8_t*)0x7fff001fee31 = t692;
    *(uint64_t*)0x7fff001fee30 = v8490;

    // 0x14217adc1: mov qword ptr [rbp - 0xc8], rax
    *(uint8_t*)0x7fff001fed6f = t693;
    *(uint8_t*)0x7fff001fed6e = t694;
    *(uint8_t*)0x7fff001fed6d = t695;
    *(uint8_t*)0x7fff001fed6c = t696;
    *(uint8_t*)0x7fff001fed6b = t697;
    *(uint8_t*)0x7fff001fed6a = t698;
    *(uint8_t*)0x7fff001fed69 = t699;
    *(uint64_t*)0x7fff001fed68 = v8517;

    // 0x14217ade9: cmp r11, rax
    *(bytes<0>*)<sym> = 0x304e43e9f89842c0;

    // 0x14217ae07: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x1;
    *(uint8_t*)0x7fff001fedc3 = 0x40;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x3d;
    *(uint64_t*)0x7fff001fedc0 = v8562;

    // 0x14217ae2c: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x13ec9f3e086df19b;

    // 0x14217ae32: mov byte ptr [rbp - 1], bl
    *(uint8_t*)0x7fff001fee2f = 0x0;

    // 0x14217ae41: cmp r11, rsi
    *(bytes<0>*)<sym> = 0x13ec9f3e086df19c;

    // 0x14217ae7b: cmp r11, rsi
    *(bytes<0>*)<sym> = 0xecc4c4cd19566ff0;

    // 0x14217aeaa: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t700;
    *(uint8_t*)0x7fff001fedfe = t701;
    *(uint8_t*)0x7fff001fedfd = t702;
    *(uint8_t*)0x7fff001fedfc = t703;
    *(uint8_t*)0x7fff001fedfb = t704;
    *(uint8_t*)0x7fff001fedfa = t705;
    *(uint8_t*)0x7fff001fedf9 = t706;
    *(uint64_t*)0x7fff001fedf8 = v8743;

    // 0x14217aeb9: mov qword ptr [rbp - 0xf8], rdx
    *(uint8_t*)0x7fff001fed3f = t707;
    *(uint8_t*)0x7fff001fed3e = t708;
    *(uint8_t*)0x7fff001fed3d = t709;
    *(uint8_t*)0x7fff001fed3c = t710;
    *(uint8_t*)0x7fff001fed3b = t711;
    *(uint8_t*)0x7fff001fed3a = t712;
    *(uint8_t*)0x7fff001fed39 = t713;
    *(uint64_t*)0x7fff001fed38 = v8772;

    // 0x14217aecc: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x60;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x4;
    *(uint64_t*)0x7fff001fed28 = v8797;

    // 0x14217aedb: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = t714;
    *(uint8_t*)0x7fff001fedee = t715;
    *(uint8_t*)0x7fff001feded = t716;
    *(uint8_t*)0x7fff001fedec = t717;
    *(uint8_t*)0x7fff001fedeb = t718;
    *(uint8_t*)0x7fff001fedea = t719;
    *(uint8_t*)0x7fff001fede9 = t720;
    *(uint64_t*)0x7fff001fede8 = v8810;

    // 0x14217aeef: mov qword ptr [rbp - 0x110], rdx
    *(uint8_t*)0x7fff001fed27 = t721;
    *(uint8_t*)0x7fff001fed26 = t722;
    *(uint8_t*)0x7fff001fed25 = t723;
    *(uint8_t*)0x7fff001fed24 = t724;
    *(uint8_t*)0x7fff001fed23 = t725;
    *(uint8_t*)0x7fff001fed22 = t726;
    *(uint8_t*)0x7fff001fed21 = t727;
    *(uint64_t*)0x7fff001fed20 = v8825;

    // 0x14217aef6: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x7f;
    *(uint8_t*)0x7fff001fed8c = 0xff;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x1f;
    *(uint8_t*)0x7fff001fed89 = 0xee;
    *(uint64_t*)0x7fff001fed88 = v7433;

    // 0x14217af05: mov qword ptr [rbp - 0x10], rdx
    *(uint64_t*)0x7fff001fee20 = v8849;

    // 0x14217af19: mov qword ptr [rbp - 0x68], rdi
    *(uint8_t*)0x7fff001fedcf = t728;
    *(uint8_t*)0x7fff001fedce = t729;
    *(uint8_t*)0x7fff001fedcd = t730;
    *(uint8_t*)0x7fff001fedcc = t731;
    *(uint8_t*)0x7fff001fedcb = t732;
    *(uint8_t*)0x7fff001fedca = t733;
    *(uint8_t*)0x7fff001fedc9 = t734;
    *(uint64_t*)0x7fff001fedc8 = v8864;

    // 0x14217af25: mov qword ptr [rbp - 0xb0], rdi
    *(uint8_t*)0x7fff001fed87 = t735;
    *(uint8_t*)0x7fff001fed86 = t736;
    *(uint8_t*)0x7fff001fed85 = t737;
    *(uint8_t*)0x7fff001fed84 = t738;
    *(uint8_t*)0x7fff001fed83 = t739;
    *(uint8_t*)0x7fff001fed82 = t740;
    *(uint8_t*)0x7fff001fed81 = t741;
    *(uint64_t*)0x7fff001fed80 = v8877;

    // 0x14217af34: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = t742;
    *(uint8_t*)0x7fff001fed96 = t743;
    *(uint8_t*)0x7fff001fed95 = t744;
    *(uint8_t*)0x7fff001fed94 = t745;
    *(uint8_t*)0x7fff001fed93 = t746;
    *(uint8_t*)0x7fff001fed92 = t747;
    *(uint8_t*)0x7fff001fed91 = t748;
    *(uint64_t*)0x7fff001fed90 = v8890;

    // 0x14217af49: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v8905;

    // 0x14217af60: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v8927;

    // 0x14217afdd: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = t749;
    *(uint8_t*)0x7fff001feda6 = t750;
    *(uint8_t*)0x7fff001feda5 = t751;
    *(uint8_t*)0x7fff001feda4 = t752;
    *(uint8_t*)0x7fff001feda3 = t753;
    *(uint8_t*)0x7fff001feda2 = t754;
    *(uint8_t*)0x7fff001feda1 = t755;
    *(uint64_t*)0x7fff001feda0 = v9078;

    // 0x14217aff2: mov qword ptr [rbp - 0x118], rdi
    *(uint8_t*)0x7fff001fed1f = t756;
    *(uint8_t*)0x7fff001fed1e = t757;
    *(uint8_t*)0x7fff001fed1d = t758;
    *(uint8_t*)0x7fff001fed1c = t759;
    *(uint8_t*)0x7fff001fed1b = t760;
    *(uint8_t*)0x7fff001fed1a = t761;
    *(uint8_t*)0x7fff001fed19 = t762;
    *(uint64_t*)0x7fff001fed18 = v9095;

    // 0x14217b012: mov qword ptr [rsi + rax], rdx
    *(uint8_t*)0x7fff001ff03f = t763;
    *(uint8_t*)0x7fff001ff03e = t764;
    *(uint8_t*)0x7fff001ff03d = t765;
    *(uint8_t*)0x7fff001ff03c = t766;
    *(uint8_t*)0x7fff001ff03b = t767;
    *(uint8_t*)0x7fff001ff03a = t768;
    *(uint8_t*)0x7fff001ff039 = t769;
    *(uint64_t*)0x7fff001ff038 = v9125;

    // 0x14217b08e: mov qword ptr [rbp - 0x28], r9
    *(uint64_t*)0x7fff001fee08 = v8706;

    // 0x14217b0af: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = 0x5e;
    *(uint8_t*)0x7fff001fed16 = 0x13;
    *(uint8_t*)0x7fff001fed15 = 0x5d;
    *(uint8_t*)0x7fff001fed14 = 0xd7;
    *(uint8_t*)0x7fff001fed13 = 0x2a;
    *(uint8_t*)0x7fff001fed12 = 0x4;
    *(uint8_t*)0x7fff001fed11 = 0x58;
    *(uint64_t*)0x7fff001fed10 = v9307;

    // 0x14217b0ef: mov qword ptr [rbp - 0x98], rsi
    *(uint64_t*)0x7fff001fed98 = v9345;

    // 0x14217b100: mov qword ptr [rbp - 0xc0], rdx
    *(uint8_t*)0x7fff001fed77 = 0x8c;
    *(uint8_t*)0x7fff001fed76 = 0x52;
    *(uint8_t*)0x7fff001fed75 = 0x7e;
    *(uint8_t*)0x7fff001fed74 = 0xa1;
    *(uint8_t*)0x7fff001fed73 = 0xbd;
    *(uint8_t*)0x7fff001fed72 = 0xdd;
    *(uint8_t*)0x7fff001fed71 = 0xd2;
    *(uint64_t*)0x7fff001fed70 = v9366;

    // 0x14217b11e: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0xc4;
    *(uint8_t*)0x7fff001fed36 = 0x82;
    *(uint8_t*)0x7fff001fed35 = 0x28;
    *(uint8_t*)0x7fff001fed34 = 0x74;
    *(uint8_t*)0x7fff001fed33 = 0x2;
    *(uint8_t*)0x7fff001fed32 = 0xe3;
    *(uint8_t*)0x7fff001fed31 = 0x2c;
    *(uint64_t*)0x7fff001fed30 = v9333;

    // 0x14217b12b: mov qword ptr [rbp - 0xb8], rdx
    *(uint8_t*)0x7fff001fed7f = 0x4c;
    *(uint8_t*)0x7fff001fed7e = 0xfa;
    *(uint8_t*)0x7fff001fed7d = 0xc8;
    *(uint8_t*)0x7fff001fed7c = 0x54;
    *(uint8_t*)0x7fff001fed7b = 0xac;
    *(uint8_t*)0x7fff001fed7a = 0x12;
    *(uint8_t*)0x7fff001fed79 = 0x7f;
    *(uint64_t*)0x7fff001fed78 = v9422;

    // 0x14217b146: mov qword ptr [rbp - 0x20], r10
    *(uint64_t*)0x7fff001fee10 = v9054;

    // 0x14217b1da: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0xb3;
    *(uint8_t*)0x7fff001fed46 = 0x5;
    *(uint8_t*)0x7fff001fed45 = 0x37;
    *(uint8_t*)0x7fff001fed44 = 0xab;
    *(uint8_t*)0x7fff001fed43 = 0x53;
    *(uint8_t*)0x7fff001fed42 = 0xed;
    *(uint8_t*)0x7fff001fed41 = 0x80;
    *(uint64_t*)0x7fff001fed40 = v9657;

    // 0x14217b1e8: mov qword ptr [rbp - 0x60], r12
    *(uint64_t*)0x7fff001fedd0 = v8966;

    // 0x14217b20f: mov qword ptr [rbp - 0x18], r13
    *(uint64_t*)0x7fff001fee18 = v9747;

    // 0x14217b25f: mov qword ptr [rbp - 0x78], rsi
    *(uint64_t*)0x7fff001fedb8 = v9703;

    // 0x14217b297: mov qword ptr [rbp - 0x40], rdi
    *(uint64_t*)0x7fff001fedf0 = v9910;

    // 0x14217b2aa: sub eax, r10d
    *(bytes<0>*)<sym> = t770;

    // 0x14217b2ad: add eax, 0x1cbdb2ec
    *(bytes<0>*)<sym> = t771;

    // 0x14217b2ba: sub ecx, r10d
    *(bytes<0>*)<sym> = t772;

    // 0x14217b2bd: sub ecx, eax
    *(bytes<0>*)<sym> = t773;

    // 0x14217b2bf: add eax, r10d
    *(bytes<0>*)<sym> = t774;

    // 0x14217b2c7: mov dword ptr [rbp - 0x80], ecx
    *(uint8_t*)0x7fff001fedb3 = t775;
    *(uint8_t*)0x7fff001fedb2 = t776;
    *(uint8_t*)0x7fff001fedb1 = t777;
    *(uint32_t*)0x7fff001fedb0 = v9982;

    // 0x14217b3dd: mov qword ptr [rcx + rbx], r14
    *(uint8_t*)0x7fff001ff037 = 0x0;
    *(uint8_t*)0x7fff001ff036 = 0x0;
    *(uint8_t*)0x7fff001ff035 = 0x0;
    *(uint8_t*)0x7fff001ff034 = 0x0;
    *(uint8_t*)0x7fff001ff033 = 0x0;
    *(uint8_t*)0x7fff001ff032 = 0x0;
    *(uint8_t*)0x7fff001ff031 = 0x0;
    *(uint64_t*)0x7fff001ff030 = v9464;

    // 0x14217b3f5: cmp r15, rcx
    *(bytes<0>*)<sym> = 0x0;

    // 0x14217b402: mov qword ptr [rbp - 0x30], rcx
    *(uint64_t*)0x7fff001fee00 = v10344;

    // 0x14217b486: mov qword ptr [rbp - 0x88], rcx
    *(uint64_t*)0x7fff001feda8 = v10500;

    // 0x14217b51d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x1;
    *(uint8_t*)0x7fff001fed4b = 0x40;
    *(uint8_t*)0x7fff001fed4a = 0x1c;
    *(uint8_t*)0x7fff001fed49 = 0x7;
    *(uint64_t*)0x7fff001fed48 = v10665;

    // 0x14217b64b: cmp r10, rcx
    *(bytes<0>*)<sym> = 0x67f1ed626f7e935c;

    // 0x14217b687: mov qword ptr [rcx + r9], r12
    *(uint8_t*)0x7fff001ff02f = 0x0;
    *(uint8_t*)0x7fff001ff02e = 0x0;
    *(uint8_t*)0x7fff001ff02d = 0x0;
    *(uint8_t*)0x7fff001ff02c = 0x0;
    *(uint8_t*)0x7fff001ff02b = 0x0;
    *(uint8_t*)0x7fff001ff02a = 0x0;
    *(uint8_t*)0x7fff001ff029 = 0x0;
    *(uint64_t*)0x7fff001ff028 = v11076;

    // 0x14217b68e: mov qword ptr [rbp - 0x50], r10
    *(uint64_t*)0x7fff001fede0 = v11089;

    // 0x14217b768: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v11343;

    // 0x14217b798: mov qword ptr [rbp - 0x30], r10
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v11405;

    // 0x14217b7a6: mov qword ptr [rbp - 0x60], rsi
    *(uint8_t*)0x7fff001fedd7 = 0x1b;
    *(uint8_t*)0x7fff001fedd6 = 0xec;
    *(uint8_t*)0x7fff001fedd5 = 0x42;
    *(uint8_t*)0x7fff001fedd4 = 0x3c;
    *(uint8_t*)0x7fff001fedd3 = 0x81;
    *(uint8_t*)0x7fff001fedd2 = 0x53;
    *(uint8_t*)0x7fff001fedd1 = 0x5f;
    *(uint64_t*)0x7fff001fedd0 = v11434;

    // 0x14217b83d: mov qword ptr [rbp - 0xd0], r14
    *(uint8_t*)0x7fff001fed67 = 0xc6;
    *(uint8_t*)0x7fff001fed66 = 0x28;
    *(uint8_t*)0x7fff001fed65 = 0x5f;
    *(uint8_t*)0x7fff001fed64 = 0x16;
    *(uint8_t*)0x7fff001fed63 = 0x62;
    *(uint8_t*)0x7fff001fed62 = 0x41;
    *(uint8_t*)0x7fff001fed61 = 0xd1;
    *(uint64_t*)0x7fff001fed60 = v10607;

    // 0x14217b846: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v11627;

    // 0x14217b86d: mov qword ptr [rbp - 0xe0], rcx
    *(uint8_t*)0x7fff001fed57 = 0xcd;
    *(uint8_t*)0x7fff001fed56 = 0xa1;
    *(uint8_t*)0x7fff001fed55 = 0x3;
    *(uint8_t*)0x7fff001fed54 = 0x31;
    *(uint8_t*)0x7fff001fed53 = 0x77;
    *(uint8_t*)0x7fff001fed52 = 0x88;
    *(uint8_t*)0x7fff001fed51 = 0x81;
    *(uint64_t*)0x7fff001fed50 = v11675;

    // 0x14217b8b8: mov qword ptr [rbp - 0x78], rcx
    *(uint8_t*)0x7fff001fedbf = 0xa9;
    *(uint8_t*)0x7fff001fedbe = 0x64;
    *(uint8_t*)0x7fff001fedbd = 0x13;
    *(uint8_t*)0x7fff001fedbc = 0xaa;
    *(uint8_t*)0x7fff001fedbb = 0xdd;
    *(uint8_t*)0x7fff001fedba = 0xc9;
    *(uint8_t*)0x7fff001fedb9 = 0xf;
    *(uint64_t*)0x7fff001fedb8 = v11769;

    // 0x14217b8f9: mov dword ptr [rcx + r11], edx
    *(uint8_t*)0x7fff001ff023 = t775;
    *(uint8_t*)0x7fff001ff022 = t776;
    *(uint8_t*)0x7fff001ff021 = t777;
    *(uint8_t*)0x7fff001ff020 = t778;
    *(uint32_t*)0x7fff001ff020 = v9982;

    // 0x14217b914: mov qword ptr [rbp - 0xd8], rcx
    *(uint8_t*)0x7fff001fed5f = 0x6f;
    *(uint8_t*)0x7fff001fed5e = 0x46;
    *(uint8_t*)0x7fff001fed5d = 0x1c;
    *(uint8_t*)0x7fff001fed5c = 0x31;
    *(uint8_t*)0x7fff001fed5b = 0xe5;
    *(uint8_t*)0x7fff001fed5a = 0xc0;
    *(uint8_t*)0x7fff001fed59 = 0x6c;
    *(uint64_t*)0x7fff001fed58 = v11864;

    // 0x14217b92a: mov qword ptr [rbp - 0x40], rcx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v11893;

    // 0x14217b95d: mov qword ptr [rbp - 0x80], rdx
    *(uint8_t*)0x7fff001fedb7 = 0x72;
    *(uint8_t*)0x7fff001fedb6 = 0x22;
    *(uint8_t*)0x7fff001fedb5 = 0xfd;
    *(uint8_t*)0x7fff001fedb4 = 0x5;
    *(uint8_t*)0x7fff001fedb3 = 0x92;
    *(uint8_t*)0x7fff001fedb2 = 0x11;
    *(uint8_t*)0x7fff001fedb1 = 0xf2;
    *(uint64_t*)0x7fff001fedb0 = v11964;

    // 0x14217ba83: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v12306;

    // 0x14217bacf: mov qword ptr [rcx + rbx], r15
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x1c;
    *(uint8_t*)0x7fff001ff009 = 0x7;
    *(uint64_t*)0x7fff001ff008 = v12381;

    // 0x14217bae0: mov qword ptr [rbp - 0x88], rax
    *(uint8_t*)0x7fff001fedaf = t779;
    *(uint8_t*)0x7fff001fedae = t780;
    *(uint8_t*)0x7fff001fedad = t781;
    *(uint8_t*)0x7fff001fedac = t782;
    *(uint8_t*)0x7fff001fedab = t783;
    *(uint8_t*)0x7fff001fedaa = t784;
    *(uint8_t*)0x7fff001feda9 = t785;
    *(uint64_t*)0x7fff001feda8 = v12412;

    // 0x14217bb1e: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = t786;
    *(uint8_t*)0x7fff001fee0e = t787;
    *(uint8_t*)0x7fff001fee0d = t788;
    *(uint8_t*)0x7fff001fee0c = t789;
    *(uint8_t*)0x7fff001fee0b = t790;
    *(uint8_t*)0x7fff001fee0a = t791;
    *(uint8_t*)0x7fff001fee09 = t792;
    *(uint64_t*)0x7fff001fee08 = v12502;

    // 0x14217bba7: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t793;
    *(uint8_t*)0x7fff001fedfe = t794;
    *(uint8_t*)0x7fff001fedfd = t795;
    *(uint8_t*)0x7fff001fedfc = t796;
    *(uint8_t*)0x7fff001fedfb = t797;
    *(uint8_t*)0x7fff001fedfa = t798;
    *(uint8_t*)0x7fff001fedf9 = t799;
    *(uint64_t*)0x7fff001fedf8 = v12719;

    // 0x14217bc8e: mov qword ptr [rbp - 0x48], r12
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12394;

    // 0x14217bcd1: mov qword ptr [rbp - 0x68], r12
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0x0;
    *(uint8_t*)0x7fff001fedca = 0x0;
    *(uint8_t*)0x7fff001fedc9 = 0x0;
    *(uint64_t*)0x7fff001fedc8 = v13083;

    // 0x14217bcf0: mov qword ptr [r12], r9
    *(uint8_t*)0x7fff001fee47 = t800;
    *(uint8_t*)0x7fff001fee46 = t801;
    *(uint8_t*)0x7fff001fee45 = t802;
    *(uint8_t*)0x7fff001fee44 = t803;
    *(uint8_t*)0x7fff001fee43 = t804;
    *(uint8_t*)0x7fff001fee42 = t805;
    *(uint8_t*)0x7fff001fee41 = t806;
    *(uint64_t*)0x7fff001fee40 = v13125;

    // 0x14217bcf8: mov qword ptr [r12 + 8], r9
    *(uint8_t*)0x7fff001fee4f = t807;
    *(uint8_t*)0x7fff001fee4e = t808;
    *(uint8_t*)0x7fff001fee4d = t809;
    *(uint8_t*)0x7fff001fee4c = t810;
    *(uint8_t*)0x7fff001fee4b = t811;
    *(uint8_t*)0x7fff001fee4a = t812;
    *(uint8_t*)0x7fff001fee49 = t813;
    *(uint64_t*)0x7fff001fee48 = v13138;

    // 0x14217bcfd: mov qword ptr [r12 + 0x30], rsi
    *(uint8_t*)0x7fff001fee77 = t814;
    *(uint8_t*)0x7fff001fee76 = t815;
    *(uint8_t*)0x7fff001fee75 = t816;
    *(uint8_t*)0x7fff001fee74 = t817;
    *(uint8_t*)0x7fff001fee73 = t818;
    *(uint8_t*)0x7fff001fee72 = t819;
    *(uint8_t*)0x7fff001fee71 = t820;
    *(uint64_t*)0x7fff001fee70 = v13037;

    // 0x14217bd24: mov qword ptr [r12 + 0x48], rsi
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x7;
    *(uint64_t*)0x7fff001fee88 = v13201;

    // 0x14217bde2: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t821;
    *(uint8_t*)0x7fff001fef2e = t822;
    *(uint8_t*)0x7fff001fef2d = t823;
    *(uint8_t*)0x7fff001fef2c = t824;
    *(uint8_t*)0x7fff001fef2b = t825;
    *(uint8_t*)0x7fff001fef2a = t826;
    *(uint8_t*)0x7fff001fef29 = t827;
    *(uint64_t*)0x7fff001fef28 = v13432;

    // 0x14217be48: mov qword ptr [r12 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v13567;

    // 0x14217be5f: mov qword ptr [r12 + 0x100], rdx
    *(uint8_t*)0x7fff001fef47 = t828;
    *(uint8_t*)0x7fff001fef46 = t829;
    *(uint8_t*)0x7fff001fef45 = t830;
    *(uint8_t*)0x7fff001fef44 = t831;
    *(uint8_t*)0x7fff001fef43 = t832;
    *(uint8_t*)0x7fff001fef42 = t833;
    *(uint8_t*)0x7fff001fef41 = t834;
    *(uint64_t*)0x7fff001fef40 = v13590;

    // 0x14217befd: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = 0x58;
    *(uint8_t*)0x7fff001fedfe = 0xf;
    *(uint8_t*)0x7fff001fedfd = 0xb7;
    *(uint8_t*)0x7fff001fedfc = 0x6f;
    *(uint8_t*)0x7fff001fedfb = 0x99;
    *(uint8_t*)0x7fff001fedfa = 0x64;
    *(uint8_t*)0x7fff001fedf9 = 0xf2;
    *(uint64_t*)0x7fff001fedf8 = v13722;

    // 0x14217bf05: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x52;
    *(uint8_t*)0x7fff001fede6 = 0xd3;
    *(uint8_t*)0x7fff001fede5 = 0xf0;
    *(uint8_t*)0x7fff001fede4 = 0x30;
    *(uint8_t*)0x7fff001fede3 = 0x85;
    *(uint8_t*)0x7fff001fede2 = 0xe4;
    *(uint8_t*)0x7fff001fede1 = 0x1c;
    *(uint64_t*)0x7fff001fede0 = v13739;

    // 0x14217bf2b: mov qword ptr [rbp - 0x98], rax
    *(uint8_t*)0x7fff001fed9f = t835;
    *(uint8_t*)0x7fff001fed9e = t836;
    *(uint8_t*)0x7fff001fed9d = t837;
    *(uint8_t*)0x7fff001fed9c = t838;
    *(uint8_t*)0x7fff001fed9b = t839;
    *(uint8_t*)0x7fff001fed9a = t840;
    *(uint8_t*)0x7fff001fed99 = t841;
    *(uint64_t*)0x7fff001fed98 = v13796;

    // 0x14217bf36: mov qword ptr [rbp - 0x90], r11
    *(uint8_t*)0x7fff001feda7 = t842;
    *(uint8_t*)0x7fff001feda6 = t843;
    *(uint8_t*)0x7fff001feda5 = t844;
    *(uint8_t*)0x7fff001feda4 = t845;
    *(uint8_t*)0x7fff001feda3 = t846;
    *(uint8_t*)0x7fff001feda2 = t847;
    *(uint8_t*)0x7fff001feda1 = t848;
    *(uint64_t*)0x7fff001feda0 = v13811;

    // 0x14217bf40: mov qword ptr [rbp - 0xa0], rsi
    *(uint8_t*)0x7fff001fed97 = t849;
    *(uint8_t*)0x7fff001fed96 = t850;
    *(uint8_t*)0x7fff001fed95 = t851;
    *(uint8_t*)0x7fff001fed94 = t852;
    *(uint8_t*)0x7fff001fed93 = t853;
    *(uint8_t*)0x7fff001fed92 = t854;
    *(uint8_t*)0x7fff001fed91 = t855;
    *(uint64_t*)0x7fff001fed90 = v13824;

    // 0x14217bf52: mov qword ptr [rbp - 0x18], r8
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v13849;

    // 0x14217bf6d: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = 0xc7;
    *(uint8_t*)0x7fff001fedde = 0x24;
    *(uint8_t*)0x7fff001feddd = 0xdf;
    *(uint8_t*)0x7fff001feddc = 0xa0;
    *(uint8_t*)0x7fff001feddb = 0xee;
    *(uint8_t*)0x7fff001fedda = 0xef;
    *(uint8_t*)0x7fff001fedd9 = 0xd2;
    *(uint64_t*)0x7fff001fedd8 = v13884;

    // 0x14217bffc: mov qword ptr [r12 + 0x158], rax
    *(uint8_t*)0x7fff001fef9f = t856;
    *(uint8_t*)0x7fff001fef9e = t857;
    *(uint8_t*)0x7fff001fef9d = t858;
    *(uint8_t*)0x7fff001fef9c = t859;
    *(uint8_t*)0x7fff001fef9b = t860;
    *(uint8_t*)0x7fff001fef9a = t861;
    *(uint8_t*)0x7fff001fef99 = t862;
    *(uint64_t*)0x7fff001fef98 = v14030;

    // 0x14217c056: mov qword ptr [r12 + 0x170], rdx
    *(uint8_t*)0x7fff001fefb7 = t863;
    *(uint8_t*)0x7fff001fefb6 = t864;
    *(uint8_t*)0x7fff001fefb5 = t865;
    *(uint8_t*)0x7fff001fefb4 = t866;
    *(uint8_t*)0x7fff001fefb3 = t867;
    *(uint8_t*)0x7fff001fefb2 = t868;
    *(uint8_t*)0x7fff001fefb1 = t869;
    *(uint64_t*)0x7fff001fefb0 = v14157;

    // 0x14217c094: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = t870;
    *(uint8_t*)0x7fff001fefde = t871;
    *(uint8_t*)0x7fff001fefdd = t872;
    *(uint8_t*)0x7fff001fefdc = t873;
    *(uint8_t*)0x7fff001fefdb = t874;
    *(uint8_t*)0x7fff001fefda = t875;
    *(uint8_t*)0x7fff001fefd9 = t876;
    *(uint64_t*)0x7fff001fefd8 = v14222;

    // 0x14217c0b0: mov qword ptr [r12 + 0x1a0], rax
    *(uint8_t*)0x7fff001fefe7 = t877;
    *(uint8_t*)0x7fff001fefe6 = t878;
    *(uint8_t*)0x7fff001fefe5 = t879;
    *(uint8_t*)0x7fff001fefe4 = t880;
    *(uint8_t*)0x7fff001fefe3 = t881;
    *(uint8_t*)0x7fff001fefe2 = t882;
    *(uint8_t*)0x7fff001fefe1 = t883;
    *(uint64_t*)0x7fff001fefe0 = v14251;

    // 0x1404367d4: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x43;
    *(uint8_t*)0x7fff001fee39 = 0x67;
    *(uint64_t*)0x7fff001fee38 = 0x1404367d9;

    // 0x1404367e1: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x43;
    *(uint8_t*)0x7fff001feff9 = 0x67;
    *(uint64_t*)0x7fff001feff8 = 0x1404367e5;

    // 0x1401c07d6: push r15
    *(uint8_t*)0x7fff001feff7 = t884;
    *(uint8_t*)0x7fff001feff6 = t885;
    *(uint8_t*)0x7fff001feff5 = t886;
    *(uint8_t*)0x7fff001feff4 = t887;
    *(uint8_t*)0x7fff001feff3 = t888;
    *(uint8_t*)0x7fff001feff2 = t889;
    *(uint8_t*)0x7fff001feff1 = t890;
    *(uint64_t*)0x7fff001feff0 = v14450;

    // 0x1401c07d8: push r14
    *(uint8_t*)0x7fff001fefef = t891;
    *(uint8_t*)0x7fff001fefee = t892;
    *(uint8_t*)0x7fff001fefed = t893;
    *(uint8_t*)0x7fff001fefec = t894;
    *(uint8_t*)0x7fff001fefeb = t895;
    *(uint8_t*)0x7fff001fefea = t896;
    *(uint8_t*)0x7fff001fefe9 = t897;
    *(uint64_t*)0x7fff001fefe8 = v14426;

    // 0x1401c07da: push r13
    *(uint8_t*)0x7fff001fefe7 = t898;
    *(uint8_t*)0x7fff001fefe6 = t899;
    *(uint8_t*)0x7fff001fefe5 = t900;
    *(uint8_t*)0x7fff001fefe4 = t901;
    *(uint8_t*)0x7fff001fefe3 = t902;
    *(uint8_t*)0x7fff001fefe2 = t903;
    *(uint8_t*)0x7fff001fefe1 = t904;
    *(uint64_t*)0x7fff001fefe0 = v14448;

    // 0x1401c07dc: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x0;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x7;
    *(uint64_t*)0x7fff001fefd8 = v14424;

    // 0x1401c07de: push rsi
    *(uint8_t*)0x7fff001fefd7 = t905;
    *(uint8_t*)0x7fff001fefd6 = t906;
    *(uint8_t*)0x7fff001fefd5 = t907;
    *(uint8_t*)0x7fff001fefd4 = t908;
    *(uint8_t*)0x7fff001fefd3 = t909;
    *(uint8_t*)0x7fff001fefd2 = t910;
    *(uint8_t*)0x7fff001fefd1 = t911;
    *(uint64_t*)0x7fff001fefd0 = v14434;

    // 0x1401c07df: push rdi
    *(uint8_t*)0x7fff001fefcf = t912;
    *(uint8_t*)0x7fff001fefce = t913;
    *(uint8_t*)0x7fff001fefcd = t914;
    *(uint8_t*)0x7fff001fefcc = t915;
    *(uint8_t*)0x7fff001fefcb = t916;
    *(uint8_t*)0x7fff001fefca = t917;
    *(uint8_t*)0x7fff001fefc9 = t918;
    *(uint64_t*)0x7fff001fefc8 = v14466;

    // 0x1401c07e0: push rbp
    *(uint8_t*)0x7fff001fefc7 = t919;
    *(uint8_t*)0x7fff001fefc6 = t920;
    *(uint8_t*)0x7fff001fefc5 = t921;
    *(uint8_t*)0x7fff001fefc4 = t922;
    *(uint8_t*)0x7fff001fefc3 = t923;
    *(uint8_t*)0x7fff001fefc2 = t924;
    *(uint8_t*)0x7fff001fefc1 = t925;
    *(uint64_t*)0x7fff001fefc0 = v14456;

    // 0x1401c07e1: push rbx
    *(uint8_t*)0x7fff001fefbf = t926;
    *(uint8_t*)0x7fff001fefbe = t927;
    *(uint8_t*)0x7fff001fefbd = t928;
    *(uint8_t*)0x7fff001fefbc = t929;
    *(uint8_t*)0x7fff001fefbb = t930;
    *(uint8_t*)0x7fff001fefba = t931;
    *(uint8_t*)0x7fff001fefb9 = t932;
    *(uint64_t*)0x7fff001fefb8 = v14464;

    // 0x1401c07ef: mov qword ptr [rsp + 0x30], rdx
    *(uint8_t*)0x7fff001fef17 = t933;
    *(uint8_t*)0x7fff001fef16 = t934;
    *(uint8_t*)0x7fff001fef15 = t935;
    *(uint8_t*)0x7fff001fef14 = t936;
    *(uint8_t*)0x7fff001fef13 = t937;
    *(uint8_t*)0x7fff001fef12 = t938;
    *(uint8_t*)0x7fff001fef11 = t939;
    *(uint64_t*)0x7fff001fef10 = v14470;

    // 0x1401c08d6: call rax
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x1;
    *(uint8_t*)0x7fff001feedb = 0x40;
    *(uint8_t*)0x7fff001feeda = 0x1c;
    *(uint8_t*)0x7fff001feed9 = 0x8;
    *(uint64_t*)0x7fff001feed8 = 0x1401c08d8;

    // 0xc7ac146427047829: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t940;
    *(uint8_t*)0xc7ac146427047829 = t940;

    // 0xc7ac14642704782b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t941;
    *(uint8_t*)0xc7ac146427047829 = t941;

    // 0xc7ac14642704782d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t942;
    *(uint8_t*)0xc7ac146427047829 = t942;

    // 0xc7ac14642704782f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t943;
    *(uint8_t*)0xc7ac146427047829 = t943;

    // 0xc7ac146427047831: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t944;
    *(uint8_t*)0xc7ac146427047829 = t944;

    // 0xc7ac146427047833: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t945;
    *(uint8_t*)0xc7ac146427047829 = t945;

    // 0xc7ac146427047835: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t946;
    *(uint8_t*)0xc7ac146427047829 = t946;

    // 0xc7ac146427047837: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t947;
    *(uint8_t*)0xc7ac146427047829 = t947;

    // 0xc7ac146427047839: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t948;
    *(uint8_t*)0xc7ac146427047829 = t948;

    // 0xc7ac14642704783b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t949;
    *(uint8_t*)0xc7ac146427047829 = t949;

    // 0xc7ac14642704783d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t950;
    *(uint8_t*)0xc7ac146427047829 = t950;

    // 0xc7ac14642704783f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t951;
    *(uint8_t*)0xc7ac146427047829 = t951;

    // 0xc7ac146427047841: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t952;
    *(uint8_t*)0xc7ac146427047829 = t952;

    // 0xc7ac146427047843: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t953;
    *(uint8_t*)0xc7ac146427047829 = t953;

    // 0xc7ac146427047845: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t954;
    *(uint8_t*)0xc7ac146427047829 = t954;

    // 0xc7ac146427047847: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t955;
    *(uint8_t*)0xc7ac146427047829 = t955;

    // 0xc7ac146427047849: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t956;
    *(uint8_t*)0xc7ac146427047829 = t956;

    // 0xc7ac14642704784b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t957;
    *(uint8_t*)0xc7ac146427047829 = t957;

    // 0xc7ac14642704784d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t958;
    *(uint8_t*)0xc7ac146427047829 = t958;

    // 0xc7ac14642704784f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t959;
    *(uint8_t*)0xc7ac146427047829 = t959;

    // 0xc7ac146427047851: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t960;
    *(uint8_t*)0xc7ac146427047829 = t960;

    // 0xc7ac146427047853: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t961;
    *(uint8_t*)0xc7ac146427047829 = t961;

    // 0xc7ac146427047855: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t962;
    *(uint8_t*)0xc7ac146427047829 = t962;

    // 0xc7ac146427047857: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t963;
    *(uint8_t*)0xc7ac146427047829 = t963;

    // 0xc7ac146427047859: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t964;
    *(uint8_t*)0xc7ac146427047829 = t964;

    // 0xc7ac14642704785b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t965;
    *(uint8_t*)0xc7ac146427047829 = t965;

    // 0xc7ac14642704785d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t966;
    *(uint8_t*)0xc7ac146427047829 = t966;

    // 0xc7ac14642704785f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t967;
    *(uint8_t*)0xc7ac146427047829 = t967;

    // 0xc7ac146427047861: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t968;
    *(uint8_t*)0xc7ac146427047829 = t968;

    // 0xc7ac146427047863: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t969;
    *(uint8_t*)0xc7ac146427047829 = t969;

    // 0xc7ac146427047865: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t970;
    *(uint8_t*)0xc7ac146427047829 = t970;

    // 0xc7ac146427047867: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t971;
    *(uint8_t*)0xc7ac146427047829 = t971;

    // 0xc7ac146427047869: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t972;
    *(uint8_t*)0xc7ac146427047829 = t972;

    // 0xc7ac14642704786b: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t973;
    *(uint8_t*)0xc7ac146427047829 = t973;

    // 0xc7ac14642704786d: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t974;
    *(uint8_t*)0xc7ac146427047829 = t974;

    // 0xc7ac14642704786f: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t975;
    *(uint8_t*)0xc7ac146427047829 = t975;

    // 0xc7ac146427047871: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t976;
    *(uint8_t*)0xc7ac146427047829 = t976;

    // 0xc7ac146427047873: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t977;
    *(uint8_t*)0xc7ac146427047829 = t977;

    // 0xc7ac146427047875: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t978;
    *(uint8_t*)0xc7ac146427047829 = t978;

    // 0xc7ac146427047877: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t979;
    *(uint8_t*)0xc7ac146427047829 = t979;

    // 0xc7ac146427047879: add byte ptr [rax], al
    *(uint8_t*)0xc7ac146427047829 = t980;
    *(uint8_t*)0xc7ac146427047829 = t980;
```
