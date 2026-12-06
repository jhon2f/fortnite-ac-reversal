# Devirtualized pseudocode — chain driver_14047aad9

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14047aad9` |
| seed | `0xe15a31e395e3faa0` |
| insns_emulated | `3737` |
| expected_insns | `1065` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0xaf80689b3eafe181` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 995 |
| raw mem_writes | 6490 |
| stmts after lifting | 2349 |
| constant-only writes before fold | 1163 |
| constant-only writes after fold  | 1163 |
| byte-stores coalesced | 119 |
| stmts killed by DCE | 571 |
| CSE duplicate RHS avoided | 86 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.77 |

## Final register state (meta.final_regs)

```
   rax = 0xaf80689b3eafcd1d
   rcx = 0xffff
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0xaf80689b3eafe183
```

## CSE common sub-expressions

```
    t1 = (v3662 + v3401)
    t2 = (v2892 - v3688)
    t3 = (v3704 + v3696)
    t4 = (v3738 + v3688)
    t5 = (v4616 ^ v4612)
    t6 = (v4618 * v4612)
    t7 = (v4629 >> 0x3c)
    t8 = (v4638 >> 0x20)
    t9 = (v4640 >> (zext<64>(extract<7:0>(v4631)) & 0x3f))
   t10 = (v4647 ^ v4625)
   t11 = (v4663 ^ v4661)
   t12 = (v4667 * v4661)
   t13 = (v4678 >> 0x3c)
   t14 = (v4687 >> 0x20)
   t15 = (v4689 >> (zext<64>(extract<7:0>(v4680)) & 0x3f))
   t16 = (v4654 * v4612)
   t17 = (v4696 ^ v4674)
   t18 = (v4707 * v4661)
   t19 = (v4703 ^ v4714)
   t20 = (v4727 ^ v4725)
   t21 = (v4729 * v4725)
   t22 = (v4740 >> 0x3c)
   t23 = (v4749 >> 0x20)
   t24 = (v4751 >> (zext<64>(extract<7:0>(v4742)) & 0x3f))
   t25 = (v4765 + v4718)
   t26 = (v4758 ^ v4736)
   t27 = (v4775 * v4725)
   t28 = (v4782 ^ v4714)
   t29 = (v4793 ^ v4786)
   t30 = (v4804 ^ v4802)
   t31 = (v4806 * v4802)
   t32 = (v4817 >> 0x3c)
   t33 = (v4826 >> 0x20)
   t34 = (v4828 >> (zext<64>(extract<7:0>(v4819)) & 0x3f))
   t35 = (v4835 ^ v4813)
   t36 = (v4842 * v4802)
   t37 = (v4849 ^ v4714)
   t38 = (v4860 ^ v4853)
   t39 = (v4862 | v4795)
   t40 = concat(0x0, ((v4881 == 1) ? 0x1 : 0x0))
   t41 = (v4887 ^ v4885)
   t42 = (v4889 * v4885)
   t43 = (v4900 >> 0x3c)
   t44 = (v4909 >> 0x20)
   t45 = (v4911 >> (zext<64>(extract<7:0>(v4902)) & 0x3f))
   t46 = (v4918 ^ v4896)
   t47 = (v4938 * v4885)
   t48 = (v4945 ^ v4714)
   t49 = concat(0x0, ((v4964 == 1) ? 0x1 : 0x0))
   t50 = zext<?>(v4976)
   t51 = (v4767 * v4984)
   t52 = (v5236 - v5208)
   t53 = (v5246 + v5208)
   t54 = (v5438 - v5445)
   t55 = (v5461 + v5453)
   t56 = (v5479 ^ v5475)
   t57 = (v5481 * v5475)
   t58 = (v5492 >> 0x3c)
   t59 = (v5501 >> 0x20)
   t60 = (v5503 >> (zext<64>(extract<7:0>(v5494)) & 0x3f))
   t61 = (v5510 ^ v5488)
   t62 = (v5525 * v5475)
   t63 = (v5538 ^ v5536)
   t64 = (v5542 * v5536)
   t65 = (v5553 >> 0x3c)
   t66 = (v5562 >> 0x20)
   t67 = (v5564 >> (zext<64>(extract<7:0>(v5555)) & 0x3f))
   t68 = (v5571 ^ v5549)
   t69 = (v5578 * v5536)
   t70 = (v5532 ^ v5585)
   t71 = (v5596 ^ v5589)
   t72 = (v5477 ^ v5605)
   t73 = (v5607 * v5605)
   t74 = (v5618 >> 0x3c)
   t75 = (v5627 >> 0x20)
   t76 = (v5629 >> (zext<64>(extract<7:0>(v5620)) & 0x3f))
   t77 = (v5636 ^ v5614)
   t78 = (v5643 * v5605)
   t79 = (v5650 ^ v5585)
   t80 = (v5663 ^ v5661)
   t81 = (v5667 * v5661)
   t82 = (v5678 >> 0x3c)
   t83 = (v5687 >> 0x20)
   t84 = (v5689 >> (zext<64>(extract<7:0>(v5680)) & 0x3f))
   t85 = (v5703 ^ v5654)
   t86 = (v5705 | v5598)
   t87 = (v5696 ^ v5674)
   t88 = (v5719 * v5661)
   t89 = (v5726 ^ v5585)
   t90 = (v5737 ^ v5730)
   t91 = (v5757 - v5517)
   t92 = (v5739 | v5712)
   t93 = concat(0x0, ((v5796 == 1) ? 0x1 : 0x0))
   t94 = (v5804 ^ v5802)
   t95 = (v5806 * v5802)
   t96 = (v5817 >> 0x3c)
   t97 = (v5826 >> 0x20)
   t98 = (v5828 >> (zext<64>(extract<7:0>(v5819)) & 0x3f))
   t99 = zext<?>(v5842)
  t100 = (v5835 ^ v5813)
  t101 = (v5863 * v5802)
  t102 = (v5870 ^ v5585)
  t103 = (v5892 - v5517)
  t104 = (v5894 - v5780)
  t105 = (v5914 ^ v5910)
  t106 = (v5916 * v5910)
  t107 = (v5927 >> 0x3c)
  t108 = (v5936 >> 0x20)
  t109 = (v5938 >> (zext<64>(extract<7:0>(v5929)) & 0x3f))
  t110 = (v5952 + v5902)
  t111 = (v5945 ^ v5923)
  t112 = (v5962 * v5910)
  t113 = (v5975 ^ v5973)
  t114 = (v5977 * v5973)
  t115 = (v5988 >> 0x3c)
  t116 = (v5997 >> 0x20)
  t117 = (v5999 >> (zext<64>(extract<7:0>(v5990)) & 0x3f))
  t118 = (v6006 ^ v5984)
  t119 = (v6013 * v5973)
  t120 = (v6020 ^ v5969)
  t121 = (v6033 ^ v6031)
  t122 = (v6037 * v6031)
  t123 = (v6048 >> 0x3c)
  t124 = (v6057 >> 0x20)
  t125 = (v6059 >> (zext<64>(extract<7:0>(v6050)) & 0x3f))
  t126 = (v6073 ^ v6024)
  t127 = (v6066 ^ v6044)
  t128 = (v6082 * v6031)
  t129 = (v6089 ^ v5969)
  t130 = (v6100 ^ v6093)
  t131 = (v6102 | v6075)
  t132 = (v6118 ^ v6116)
  t133 = (v6122 * v6116)
  t134 = (v6133 >> 0x3c)
  t135 = (v6142 >> 0x20)
  t136 = (v6144 >> (zext<64>(extract<7:0>(v6135)) & 0x3f))
  t137 = (v6151 ^ v6129)
  t138 = (v6158 * v6116)
  t139 = (v6165 ^ v5969)
  t140 = (v6176 ^ v6169)
  t141 = (v5954 * v5850)
  t142 = (v5780 + v6185)
  t143 = (v6200 + v5517)
  t144 = (v6210 - v6202)
  t145 = (v6178 | v6109)
  t146 = concat(0x0, ((v6249 == 1) ? 0x1 : 0x0))
  t147 = (v6257 ^ v6255)
  t148 = (v6259 * v6255)
  t149 = (v6270 >> 0x3c)
  t150 = (v6279 >> 0x20)
  t151 = (v6281 >> (zext<64>(extract<7:0>(v6272)) & 0x3f))
  t152 = (v6288 ^ v6266)
  t153 = (v6313 * v6255)
  t154 = (v6320 ^ v5969)
  t155 = (v6324 - v5517)
  t156 = (v6331 - v5780)
  t157 = (v6339 - v6185)
  t158 = (v6363 + v6355)
  t159 = (v6202 + v2805)
  t160 = (v6381 + v6393)
  t161 = zext<?>(v6426)
  t162 = zext<?>(v6429)
  t163 = zext<?>(v6439)
  t164 = zext<?>(v6442)
  t165 = zext<?>(v6450)
  t166 = zext<?>(v6459)
  t167 = zext<?>(v6468)
  t168 = zext<?>(v6476)
  t169 = zext<?>(v6485)
  t170 = zext<?>(v6488)
  t171 = zext<?>(v6497)
  t172 = (v6505 >> 0x15)
  t173 = zext<?>(v6514)
  t174 = zext<?>(v6517)
  t175 = (v6525 >> 0x14)
  t176 = zext<?>(v6534)
  t177 = concat(0x0, (((~(v6551) & ~(v6555)) == 1) ? 0x1 : 0x0))
  t178 = zext<?>(v6567)
  t179 = zext<?>(v6578)
  t180 = zext<?>(v6587)
  t181 = (v6588 << 0x15)
  t182 = (v6498 | v6598)
  t183 = zext<?>(v6612)
  t184 = (v6620 >> 0x2a)
  t185 = zext<?>(v6629)
  t186 = zext<?>(v6632)
  t187 = (v6640 >> 0x29)
  t188 = zext<?>(v6649)
  t189 = zext<?>(v6657)
  t190 = concat(0x0, (((~(v6674) & ~(v6678)) == 1) ? 0x1 : 0x0))
  t191 = zext<?>(v6682)
  t192 = zext<?>(v6690)
  t193 = concat(0x0, ((v6711 == 1) ? 0x1 : 0x0))
  t194 = zext<?>(v6715)
  t195 = zext<?>(v6718)
  t196 = zext<?>(v6726)
  t197 = zext<?>(v6742)
  t198 = (v6751 & v6605)
  t199 = zext<?>(v6762)
  t200 = zext<?>(v6771)
  t201 = (v6772 << 0x2a)
  t202 = (v6753 | v6782)
  t203 = (v6796 >> 0x3e)
  t204 = (v6805 >> 0x3f)
  t205 = zext<?>(v6814)
  t206 = zext<?>(v6822)
  t207 = zext<?>(v6830)
  t208 = concat(extract<63:8>(v6815), (extract<7:0>(v6814) ^ 0xe8))
  t209 = concat(extract<63:8>(v6798), (((~(v6856) & ~(v6860)) == 1) ? 0x1 : 0x0))
  t210 = concat(extract<63:8>(v6798), ((((~(v6856) & ~(v6860)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v6814) ^ 0xe8)))
  t211 = concat(0x0, (((v6711 == 1) ? 0x1 : 0x0) & (((~(v6551) & ~(v6555)) == 1) ? 0x1 : 0x0)))
  t212 = concat(0x0, ((((~(v6674) & ~(v6678)) == 1) ? 0x1 : 0x0) | (((v6711 == 1) ? 0x1 : 0x0) & (((~(v6551) & ~(v6555)) == 1) ? 0x1 : 0x0))))
  t213 = zext<?>(v6885)
  t214 = zext<?>(v6893)
  t215 = concat(extract<63:8>(v6894), ((v6907 == 1) ? 0x1 : 0x0))
  t216 = concat(extract<63:8>(v6894), (((v6907 == 1) ? 0x1 : 0x0) & ((((~(v6674) & ~(v6678)) == 1) ? 0x1 : 0x0) | (((v6711 == 1) ? 0x1 : 0x0) & (((~(v6551) & ~(v6555)) == 1) ? 0x1 : 0x0)))))
  t217 = concat(0x0, (((~(v6920) & ~(v6924)) == 1) ? 0x1 : 0x0))
  t218 = concat(0x0, ((((~(v6920) & ~(v6924)) == 1) ? 0x1 : 0x0) | (((v6907 == 1) ? 0x1 : 0x0) & ((((~(v6674) & ~(v6678)) == 1) ? 0x1 : 0x0) | (((v6711 == 1) ? 0x1 : 0x0) & (((~(v6551) & ~(v6555)) == 1) ? 0x1 : 0x0))))))
  t219 = concat(0x0, (((((~(v6920) & ~(v6924)) == 1) ? 0x1 : 0x0) | (((v6907 == 1) ? 0x1 : 0x0) & ((((~(v6674) & ~(v6678)) == 1) ? 0x1 : 0x0) | (((v6711 == 1) ? 0x1 : 0x0) & (((~(v6551) & ~(v6555)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v6856) & ~(v6860)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v6814) ^ 0xe8))))
  t220 = concat(0x0, ~((((((~(v6920) & ~(v6924)) == 1) ? 0x1 : 0x0) | (((v6907 == 1) ? 0x1 : 0x0) & ((((~(v6674) & ~(v6678)) == 1) ? 0x1 : 0x0) | (((v6711 == 1) ? 0x1 : 0x0) & (((~(v6551) & ~(v6555)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v6856) & ~(v6860)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v6814) ^ 0xe8)))))
  t221 = zext<?>(v6945)
  t222 = (v6946 << 0x3f)
  t223 = ((extract<0:0>((v6789 >> 0x3f)) == 0) ? v6789 : (v6789 & (v6789 - 0x8000000000000000)))
  t224 = (v6956 | v6948)
  t225 = (v6965 - v6958)
  t226 = (v6975 * v6977)
  t227 = (v6958 + v6979)
  t228 = -(v6983)
  t229 = (v7002 + v7000)
  t230 = (v7063 - v6983)
  t231 = (v6983 + v7078)
  t232 = (v7010 - v7078)
  t233 = (v7078 + v6979)
  t234 = (v6967 - v7098)
  t235 = (v7082 + v7118)
  t236 = (v7106 - v7118)
  t237 = (v7130 * v7151)
  t238 = (v7158 + v7122)
  t239 = (v7179 - v7181)
  t240 = (v7193 | v7140)
  t241 = (v7276 * v7258)
  t242 = (v7278 + v7181)
  t243 = (v7301 | v6977)
  t244 = (v7303 | v7235)
  t245 = (v7317 - v6424)
  t246 = (v7327 * v7319)
  t247 = (v7334 + v6424)
  t248 = zext<?>(v7352)
  t249 = zext<?>(v7360)
  t250 = zext<?>(v7367)
  t251 = zext<?>(v7378)
  t252 = zext<?>(v7381)
  t253 = zext<?>(v7389)
  t254 = zext<?>(v7397)
  t255 = (v7414 >> 0x1f)
  t256 = zext<?>(v7423)
  t257 = zext<?>(v7426)
  t258 = zext<?>(v7434)
  t259 = zext<?>(v7437)
  t260 = concat(0x0, (((~(v7454) & ~(v7458)) == 1) ? 0x1 : 0x0))
  t261 = concat(0x0, (((~(v7471) & ~(v7475)) == 1) ? 0x1 : 0x0))
  t262 = zext<?>(v7479)
  t263 = zext<?>(v7490)
  t264 = zext<?>(v7498)
  t265 = zext<?>(v7507)
  t266 = zext<?>(v7516)
  t267 = (v7508 << 0x1f)
  t268 = (v7398 | v7524)
  t269 = (v7350 >> 0x3e)
  t270 = concat(0x0, (0x3 | extract<7:0>(v7538)))
  t271 = concat(extract<63:8>(v7427), (((~(v7585) & ~(v7589)) == 1) ? 0x1 : 0x0))
  t272 = zext<?>(v7610)
  t273 = concat(0x53e4ca0db5590e, ((v7624 == 1) ? 0x1 : 0x0))
  t274 = concat(0x0, ((((~(v7454) & ~(v7458)) == 1) ? 0x1 : 0x0) & ((v7624 == 1) ? 0x1 : 0x0)))
  t275 = concat(0x0, (((((~(v7454) & ~(v7458)) == 1) ? 0x1 : 0x0) & ((v7624 == 1) ? 0x1 : 0x0)) | (((~(v7585) & ~(v7589)) == 1) ? 0x1 : 0x0)))
  t276 = concat(extract<63:8>(v7676), (((~(v7644) & ~(v7648)) == 1) ? 0x1 : 0x0))
  t277 = zext<?>(v7702)
  t278 = zext<?>(v7711)
  t279 = concat(0x53e4ca0db5590e, ((v7725 == 1) ? 0x1 : 0x0))
  t280 = concat(0x0, (0x3 + v7553))
  t281 = concat(0x0, ((0x3 + v7553) + (((((~(v7454) & ~(v7458)) == 1) ? 0x1 : 0x0) & ((v7624 == 1) ? 0x1 : 0x0)) | (((~(v7585) & ~(v7589)) == 1) ? 0x1 : 0x0))))
  t282 = concat(0x0, ((((~(v7471) & ~(v7475)) == 1) ? 0x1 : 0x0) & ((v7725 == 1) ? 0x1 : 0x0)))
  t283 = concat(0x0, (((((~(v7471) & ~(v7475)) == 1) ? 0x1 : 0x0) & ((v7725 == 1) ? 0x1 : 0x0)) | (((~(v7644) & ~(v7648)) == 1) ? 0x1 : 0x0)))
  t284 = concat(0x0, ((((((~(v7471) & ~(v7475)) == 1) ? 0x1 : 0x0) & ((v7725 == 1) ? 0x1 : 0x0)) | (((~(v7644) & ~(v7648)) == 1) ? 0x1 : 0x0)) + (0x3 | extract<7:0>(v7538))))
  t285 = concat(0x0, (((0x3 + v7553) + (((((~(v7454) & ~(v7458)) == 1) ? 0x1 : 0x0) & ((v7624 == 1) ? 0x1 : 0x0)) | (((~(v7585) & ~(v7589)) == 1) ? 0x1 : 0x0))) - ((((((~(v7471) & ~(v7475)) == 1) ? 0x1 : 0x0) & ((v7725 == 1) ? 0x1 : 0x0)) | (((~(v7644) & ~(v7648)) == 1) ? 0x1 : 0x0)) + (0x3 | extract<7:0>(v7538)))))
  t286 = (v7777 & v7531)
  t287 = zext<?>(v7787)
  t288 = (v7788 << 0x3e)
  t289 = (v7779 | v7790)
  t290 = (v7804 - v7797)
  t291 = (v7806 * v7814)
  t292 = (v7816 + v7797)
  t293 = (v7859 * v7861)
  t294 = (v7867 + v7863)
  t295 = (v7863 - v7877)
  t296 = (v7889 + v7881)
  t297 = (v7911 + v7903)
  t298 = (v7903 - v7923)
  t299 = (v7927 + v7935)
  t300 = (v7937 + 0xb636c)
  t301 = (v7939 * v7947)
  t302 = (v7947 | v7921)
  t303 = (v7970 | v7861)
  t304 = (v7972 * v7851)
  t305 = (v7962 - v7979)
  t306 = (v7983 + v4523)
  t307 = (v7991 * v7953)
  t308 = (v8012 - v7979)
  t309 = (v7979 + v3567)
  t310 = (v8014 - v7999)
  t311 = (v8022 + v7999)
  t312 = (v8071 - v8069)
  t313 = (v8104 - v8106)
  t314 = (v8108 * v7814)
  t315 = (v8116 + v8106)
  t316 = (v8154 + v5874)
  t317 = (v8181 * v7861)
  t318 = (v7927 - v7949)
  t319 = (v8195 + v8187)
  t320 = (v8183 + v2983)
  t321 = (v8209 + v7877)
  t322 = (v8225 + v7923)
  t323 = (v8233 + v7949)
  t324 = (v8257 + v8249)
  t325 = (v8259 + v7652)
  t326 = extract<63:56>(v2048)
  t327 = extract<55:48>(v2048)
  t328 = extract<47:40>(v2048)
  t329 = extract<39:32>(v2048)
  t330 = extract<31:24>(v2048)
  t331 = extract<23:16>(v2048)
  t332 = extract<15:8>(v2048)
  t333 = extract<63:56>(v2050)
  t334 = extract<55:48>(v2050)
  t335 = extract<47:40>(v2050)
  t336 = extract<39:32>(v2050)
  t337 = extract<31:24>(v2050)
  t338 = extract<23:16>(v2050)
  t339 = extract<15:8>(v2050)
  t340 = extract<63:56>(v2054)
  t341 = extract<55:48>(v2054)
  t342 = extract<47:40>(v2054)
  t343 = extract<39:32>(v2054)
  t344 = extract<31:24>(v2054)
  t345 = extract<23:16>(v2054)
  t346 = extract<15:8>(v2054)
  t347 = extract<63:56>(v2058)
  t348 = extract<55:48>(v2058)
  t349 = extract<47:40>(v2058)
  t350 = extract<39:32>(v2058)
  t351 = extract<31:24>(v2058)
  t352 = extract<23:16>(v2058)
  t353 = extract<15:8>(v2058)
  t354 = extract<63:56>(v2056)
  t355 = extract<55:48>(v2056)
  t356 = extract<47:40>(v2056)
  t357 = extract<39:32>(v2056)
  t358 = extract<31:24>(v2056)
  t359 = extract<23:16>(v2056)
  t360 = extract<15:8>(v2056)
  t361 = extract<63:56>(v2051)
  t362 = extract<55:48>(v2051)
  t363 = extract<47:40>(v2051)
  t364 = extract<39:32>(v2051)
  t365 = extract<31:24>(v2051)
  t366 = extract<23:16>(v2051)
  t367 = extract<15:8>(v2051)
  t368 = extract<63:56>(v2053)
  t369 = extract<55:48>(v2053)
  t370 = extract<47:40>(v2053)
  t371 = extract<39:32>(v2053)
  t372 = extract<31:24>(v2053)
  t373 = extract<23:16>(v2053)
  t374 = extract<15:8>(v2053)
  t375 = extract<63:56>(v2055)
  t376 = extract<55:48>(v2055)
  t377 = extract<47:40>(v2055)
  t378 = extract<39:32>(v2055)
  t379 = extract<31:24>(v2055)
  t380 = extract<23:16>(v2055)
  t381 = extract<15:8>(v2055)
  t382 = extract<63:56>(v2057)
  t383 = extract<55:48>(v2057)
  t384 = extract<47:40>(v2057)
  t385 = extract<39:32>(v2057)
  t386 = extract<31:24>(v2057)
  t387 = extract<23:16>(v2057)
  t388 = extract<15:8>(v2057)
  t389 = extract<63:56>(v2403)
  t390 = extract<55:48>(v2403)
  t391 = extract<47:40>(v2403)
  t392 = extract<39:32>(v2403)
  t393 = extract<31:24>(v2403)
  t394 = extract<23:16>(v2403)
  t395 = extract<15:8>(v2403)
  t396 = extract<63:56>(v2059)
  t397 = extract<55:48>(v2059)
  t398 = extract<47:40>(v2059)
  t399 = extract<39:32>(v2059)
  t400 = extract<31:24>(v2059)
  t401 = extract<23:16>(v2059)
  t402 = extract<15:8>(v2059)
  t403 = extract<63:56>(v2049)
  t404 = extract<55:48>(v2049)
  t405 = extract<47:40>(v2049)
  t406 = extract<39:32>(v2049)
  t407 = extract<31:24>(v2049)
  t408 = extract<23:16>(v2049)
  t409 = extract<15:8>(v2049)
  t410 = extract<63:56>(v2818)
  t411 = extract<55:48>(v2818)
  t412 = extract<47:40>(v2818)
  t413 = extract<39:32>(v2818)
  t414 = extract<31:24>(v2818)
  t415 = extract<23:16>(v2818)
  t416 = extract<15:8>(v2818)
  t417 = extract<63:56>(v2831)
  t418 = extract<55:48>(v2831)
  t419 = extract<47:40>(v2831)
  t420 = extract<39:32>(v2831)
  t421 = extract<31:24>(v2831)
  t422 = extract<23:16>(v2831)
  t423 = extract<15:8>(v2831)
  t424 = extract<63:56>(v2957)
  t425 = extract<55:48>(v2957)
  t426 = extract<47:40>(v2957)
  t427 = extract<39:32>(v2957)
  t428 = extract<31:24>(v2957)
  t429 = extract<23:16>(v2957)
  t430 = extract<15:8>(v2957)
  t431 = extract<63:56>(v2970)
  t432 = extract<55:48>(v2970)
  t433 = extract<47:40>(v2970)
  t434 = extract<39:32>(v2970)
  t435 = extract<31:24>(v2970)
  t436 = extract<23:16>(v2970)
  t437 = extract<15:8>(v2970)
  t438 = extract<63:56>(v2996)
  t439 = extract<55:48>(v2996)
  t440 = extract<47:40>(v2996)
  t441 = extract<39:32>(v2996)
  t442 = extract<31:24>(v2996)
  t443 = extract<23:16>(v2996)
  t444 = extract<15:8>(v2996)
  t445 = extract<63:56>(v3024)
  t446 = extract<55:48>(v3024)
  t447 = extract<47:40>(v3024)
  t448 = extract<39:32>(v3024)
  t449 = extract<31:24>(v3024)
  t450 = extract<23:16>(v3024)
  t451 = extract<15:8>(v3024)
  t452 = extract<63:56>(v3037)
  t453 = extract<55:48>(v3037)
  t454 = extract<47:40>(v3037)
  t455 = extract<39:32>(v3037)
  t456 = extract<31:24>(v3037)
  t457 = extract<23:16>(v3037)
  t458 = extract<15:8>(v3037)
  t459 = extract<63:56>(v3050)
  t460 = extract<55:48>(v3050)
  t461 = extract<47:40>(v3050)
  t462 = extract<39:32>(v3050)
  t463 = extract<31:24>(v3050)
  t464 = extract<23:16>(v3050)
  t465 = extract<15:8>(v3050)
  t466 = extract<63:56>(v3063)
  t467 = extract<55:48>(v3063)
  t468 = extract<47:40>(v3063)
  t469 = extract<39:32>(v3063)
  t470 = extract<31:24>(v3063)
  t471 = extract<23:16>(v3063)
  t472 = extract<15:8>(v3063)
  t473 = extract<63:56>(v3022)
  t474 = extract<55:48>(v3022)
  t475 = extract<47:40>(v3022)
  t476 = extract<39:32>(v3022)
  t477 = extract<31:24>(v3022)
  t478 = extract<23:16>(v3022)
  t479 = extract<15:8>(v3022)
  t480 = extract<63:56>(v3401)
  t481 = extract<55:48>(v3401)
  t482 = extract<47:40>(v3401)
  t483 = extract<39:32>(v3401)
  t484 = extract<31:24>(v3401)
  t485 = extract<23:16>(v3401)
  t486 = extract<15:8>(v3401)
  t487 = extract<63:56>(v3742)
  t488 = extract<55:48>(v3742)
  t489 = extract<47:40>(v3742)
  t490 = extract<39:32>(v3742)
  t491 = extract<31:24>(v3742)
  t492 = extract<23:16>(v3742)
  t493 = extract<15:8>(v3742)
  t494 = (v4949 - v4956)
  t495 = (extract<31:0>(v4974) & extract<31:0>(v4883))
  t496 = extract<63:56>(v4977)
  t497 = extract<55:48>(v4977)
  t498 = extract<47:40>(v4977)
  t499 = extract<39:32>(v4977)
  t500 = extract<31:24>(v4976)
  t501 = extract<23:16>(v4976)
  t502 = extract<15:8>(v4976)
  t503 = (extract<31:0>(v5800) & 0x1)
  t504 = extract<63:56>(v5843)
  t505 = extract<55:48>(v5843)
  t506 = extract<47:40>(v5843)
  t507 = extract<39:32>(v5843)
  t508 = extract<31:24>(v5842)
  t509 = extract<23:16>(v5842)
  t510 = extract<15:8>(v5842)
  t511 = extract<63:56>(v5874)
  t512 = extract<55:48>(v5874)
  t513 = extract<47:40>(v5874)
  t514 = extract<39:32>(v5874)
  t515 = extract<31:24>(v5874)
  t516 = extract<23:16>(v5874)
  t517 = extract<15:8>(v5874)
  t518 = extract<63:56>(v6403)
  t519 = extract<55:48>(v6403)
  t520 = extract<47:40>(v6403)
  t521 = extract<39:32>(v6403)
  t522 = extract<31:24>(v6403)
  t523 = extract<23:16>(v6403)
  t524 = extract<15:8>(v6403)
  t525 = extract<31:0>(v6424)
  t526 = (v6426 & 0x1fffff)
  t527 = (v6439 & 0x179d4)
  t528 = (v6442 + v6442)
  t529 = (0x179d4 + extract<31:0>(v6424))
  t530 = (v6459 & 0x1fffff)
  t531 = -(v6450)
  t532 = extract<31:0>((v6424 + v6477))
  t533 = (v6485 + 0x179d4)
  t534 = (v6488 & 0x1fffff)
  t535 = extract<31:0>(v6507)
  t536 = (v6514 & 0x1fffff)
  t537 = (extract<31:0>(v6527) & 0x139450)
  t538 = (v6497 - v6468)
  t539 = (v6468 - v6429)
  t540 = ((extract<31:0>(v6507) + 0x9ca28) + zext<?>(v6561))
  t541 = (v6567 - v6534)
  t542 = (v6578 - extract<31:0>(v6557))
  t543 = (v6587 & 0x1fffff)
  t544 = extract<31:0>(v6622)
  t545 = (v6629 & 0x1fffff)
  t546 = (extract<31:0>(v6642) & 0x19305e)
  t547 = (v6567 & 0x1fffff)
  t548 = (v6612 - v6657)
  t549 = (v6534 | extract<31:0>(v6557))
  t550 = -(v6682)
  t551 = (v6690 & 0x1fffff)
  t552 = extract<31:0>(v6713)
  t553 = (v6715 & extract<31:0>(v6557))
  t554 = (v6718 | extract<31:0>(v6680))
  t555 = (v6657 - v6517)
  t556 = ((extract<31:0>(v6622) + 0x1c982f) + zext<?>(v6736))
  t557 = (v6742 - v6649)
  t558 = (v6762 - v6726)
  t559 = (extract<31:0>(v6807) ^ extract<31:0>(v6798))
  t560 = (v6771 & 0x1fffff)
  t561 = (v6742 & 0x1fffff)
  t562 = (v6632 - v6830)
  t563 = (v6726 | v6649)
  t564 = -(v6885)
  t565 = (v6893 & 0x1fffff)
  t566 = (v6822 - v6830)
  t567 = ~((((((~(v6920) & ~(v6924)) == 1) ? 0x1 : 0x0) | (((v6907 == 1) ? 0x1 : 0x0) & ((((~(v6674) & ~(v6678)) == 1) ? 0x1 : 0x0) | (((v6711 == 1) ? 0x1 : 0x0) & (((~(v6551) & ~(v6555)) == 1) ? 0x1 : 0x0))))) ^ ((((~(v6856) & ~(v6860)) == 1) ? 0x1 : 0x0) ^ (extract<7:0>(v6814) ^ 0xe8))))
  t568 = zext<?>(v6944)
  t569 = extract<63:56>(v7258)
  t570 = extract<55:48>(v7258)
  t571 = extract<47:40>(v7258)
  t572 = extract<39:32>(v7258)
  t573 = extract<31:24>(v7258)
  t574 = extract<23:16>(v7258)
  t575 = extract<15:8>(v7258)
  t576 = extract<63:56>(v7282)
  t577 = extract<55:48>(v7282)
  t578 = extract<47:40>(v7282)
  t579 = extract<39:32>(v7282)
  t580 = extract<31:24>(v7282)
  t581 = extract<23:16>(v7282)
  t582 = extract<15:8>(v7282)
  t583 = extract<31:0>(v7350)
  t584 = extract<31:0>((v7059 + v7350))
  t585 = (v7360 - v7352)
  t586 = (v7378 & 0x7fffffff)
  t587 = (v7360 & 0x7fffffff)
  t588 = (v7367 & 0x7fffffff)
  t589 = extract<31:0>(v7416)
  t590 = (v7423 & 0x7fffffff)
  t591 = extract<31:0>((v7407 + v7416))
  t592 = (extract<31:0>(v7416) | 0xe39b5054)
  t593 = (v7381 - v7389)
  t594 = (v7397 - v7389)
  t595 = (v7434 + extract<31:0>(v7460))
  t596 = (v7479 & 0x7fffffff)
  t597 = (v7479 - v7437)
  t598 = (v7498 - extract<31:0>(v7477))
  t599 = (0x7fffffff & v7507)
  t600 = extract<63:56>(v7538)
  t601 = extract<55:48>(v7538)
  t602 = extract<47:40>(v7538)
  t603 = extract<39:32>(v7538)
  t604 = extract<31:24>(v7538)
  t605 = extract<23:16>(v7538)
  t606 = extract<15:8>(v7538)
  t607 = (v7426 - v7490)
  t608 = (0xe39b5054 + extract<31:0>(v7460))
  t609 = (v7610 & 0x7fffffff)
  t610 = (v7516 - v7490)
  t611 = extract<63:56>(v7652)
  t612 = extract<55:48>(v7652)
  t613 = extract<47:40>(v7652)
  t614 = extract<39:32>(v7652)
  t615 = extract<31:24>(v7652)
  t616 = extract<23:16>(v7652)
  t617 = extract<15:8>(v7652)
  t618 = extract<63:56>(v7162)
  t619 = extract<55:48>(v7162)
  t620 = extract<47:40>(v7162)
  t621 = extract<39:32>(v7162)
  t622 = extract<31:24>(v7162)
  t623 = extract<23:16>(v7162)
  t624 = extract<15:8>(v7162)
  t625 = extract<63:56>(v7676)
  t626 = extract<55:48>(v7676)
  t627 = extract<47:40>(v7676)
  t628 = extract<39:32>(v7676)
  t629 = extract<31:24>(v7676)
  t630 = extract<23:16>(v7676)
  t631 = extract<15:8>(v7676)
  t632 = extract<63:56>(v7338)
  t633 = extract<55:48>(v7338)
  t634 = extract<47:40>(v7338)
  t635 = extract<39:32>(v7338)
  t636 = extract<31:24>(v7338)
  t637 = extract<23:16>(v7338)
  t638 = extract<15:8>(v7338)
  t639 = (v7437 + extract<31:0>(v7477))
  t640 = -(v7702)
  t641 = (v7711 & 0x7fffffff)
  t642 = (((0x3 + v7553) + (((((~(v7454) & ~(v7458)) == 1) ? 0x1 : 0x0) & ((v7624 == 1) ? 0x1 : 0x0)) | (((~(v7585) & ~(v7589)) == 1) ? 0x1 : 0x0))) - ((((((~(v7471) & ~(v7475)) == 1) ? 0x1 : 0x0) & ((v7725 == 1) ? 0x1 : 0x0)) | (((~(v7644) & ~(v7648)) == 1) ? 0x1 : 0x0)) + (0x3 | extract<7:0>(v7538))))
  t643 = zext<?>(v7786)
  t644 = extract<63:56>(v7820)
  t645 = extract<55:48>(v7820)
  t646 = extract<47:40>(v7820)
  t647 = extract<39:32>(v7820)
  t648 = extract<31:24>(v7820)
  t649 = extract<23:16>(v7820)
  t650 = extract<15:8>(v7820)
  t651 = extract<63:56>(v8050)
  t652 = extract<55:48>(v8050)
  t653 = extract<47:40>(v8050)
  t654 = extract<39:32>(v8050)
  t655 = extract<31:24>(v8050)
  t656 = extract<23:16>(v8050)
  t657 = extract<15:8>(v8050)
  t658 = extract<63:56>(v8085)
  t659 = extract<55:48>(v8085)
  t660 = extract<47:40>(v8085)
  t661 = extract<39:32>(v8085)
  t662 = extract<31:24>(v8085)
  t663 = extract<23:16>(v8085)
  t664 = extract<15:8>(v8085)
  t665 = extract<63:56>(v8120)
  t666 = extract<55:48>(v8120)
  t667 = extract<47:40>(v8120)
  t668 = extract<39:32>(v8120)
  t669 = extract<31:24>(v8120)
  t670 = extract<23:16>(v8120)
  t671 = extract<15:8>(v8120)
  t672 = extract<63:56>(v8162)
  t673 = extract<55:48>(v8162)
  t674 = extract<47:40>(v8162)
  t675 = extract<39:32>(v8162)
  t676 = extract<31:24>(v8162)
  t677 = extract<23:16>(v8162)
  t678 = extract<15:8>(v8162)
  t679 = extract<7:0>(v8333)
  t680 = (0x2 * extract<7:0>(v8333))
  t681 = (0x3 * extract<7:0>(v8333))
  t682 = (0x4 * extract<7:0>(v8333))
  t683 = (0x5 * extract<7:0>(v8333))
  t684 = (0x6 * extract<7:0>(v8333))
  t685 = (0x7 * extract<7:0>(v8333))
  t686 = (0x8 * extract<7:0>(v8333))
  t687 = (0x9 * extract<7:0>(v8333))
  t688 = (0xa * extract<7:0>(v8333))
  t689 = (0xb * extract<7:0>(v8333))
  t690 = (0xc * extract<7:0>(v8333))
  t691 = (0xd * extract<7:0>(v8333))
  t692 = (0xe * extract<7:0>(v8333))
  t693 = (0xf * extract<7:0>(v8333))
  t694 = (0x10 * extract<7:0>(v8333))
  t695 = (0x11 * extract<7:0>(v8333))
  t696 = (0x12 * extract<7:0>(v8333))
  t697 = (0x13 * extract<7:0>(v8333))
  t698 = (0x14 * extract<7:0>(v8333))
  t699 = (0x15 * extract<7:0>(v8333))
  t700 = (0x16 * extract<7:0>(v8333))
  t701 = (0x17 * extract<7:0>(v8333))
  t702 = (0x18 * extract<7:0>(v8333))
  t703 = (0x19 * extract<7:0>(v8333))
  t704 = (0x1a * extract<7:0>(v8333))
  t705 = (0x1b * extract<7:0>(v8333))
  t706 = (0x1c * extract<7:0>(v8333))
  t707 = (0x1d * extract<7:0>(v8333))
  t708 = (0x1e * extract<7:0>(v8333))
  t709 = (0x1f * extract<7:0>(v8333))
  t710 = (0x20 * extract<7:0>(v8333))
  t711 = (0x21 * extract<7:0>(v8333))
  t712 = (0x22 * extract<7:0>(v8333))
  t713 = (0x23 * extract<7:0>(v8333))
  t714 = (0x24 * extract<7:0>(v8333))
  t715 = (0x25 * extract<7:0>(v8333))
  t716 = (0x26 * extract<7:0>(v8333))
  t717 = (0x27 * extract<7:0>(v8333))
  t718 = (0x28 * extract<7:0>(v8333))
  t719 = (0x29 * extract<7:0>(v8333))
  t720 = (0x2a * extract<7:0>(v8333))
  t721 = (0x2b * extract<7:0>(v8333))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14118c910: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x141e60fd5: mov rbp, rsp
    rbp = v2783;

    // 0x141e60fdf: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x141e60fea: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x141e60ff6: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x141e60fff: mov rbx, qword ptr [r12 + 0xa8]
    rbx = v2315;

    // 0x141e61007: mov r10, r12
    r10 = v2673;

    // 0x141e6100a: mov r12, qword ptr [r12 + 0x1a0]
    r12 = v2744;

    // 0x141e6104b: mov rsi, r13
    rsi = v2892;

    // 0x141e61051: mov rax, rsi
    rax = v2896;

    // 0x141e61068: imul r9, r14
    r9 = v2916;

    // 0x141e61079: mov rcx, qword ptr [r10 + 0x50]
    rcx = v2054;

    // 0x141e61081: mov rdx, qword ptr [r10 + 0x88]
    rdx = v2058;

    // 0x141e6108f: mov rax, qword ptr [r10 + 0xc0]
    rax = v2390;

    // 0x141e6109a: mov rax, qword ptr [r10 + 0xe8]
    rax = v2051;

    // 0x141e610a8: mov rax, qword ptr [r10 + 0xf0]
    rax = v2406;

    // 0x141e610b3: mov r9, qword ptr [r10 + 0xf8]
    r9 = v2053;

    // 0x141e610ba: mov r11, qword ptr [r10 + 0x100]
    r11 = v2055;

    // 0x141e610c8: mov rax, qword ptr [r10 + 0x150]
    rax = v2403;

    // 0x141e610d6: mov r15, qword ptr [r10 + 0x158]
    r15 = v2059;

    // 0x141e610e1: mov r15, qword ptr [r10 + 0x170]
    r15 = v2049;

    // 0x141e610ef: mov r15, qword ptr [r10 + 0x198]
    r15 = v2729;

    // 0x141e61118: mov r10, rsi
    r10 = v2896;

    // 0x141e6112b: imul r11, r14
    r11 = v3123;

    // 0x141e61150: mov r10, rsi
    r10 = v2896;

    // 0x141e61163: imul r11, r14
    r11 = v3185;

    // 0x141e61188: mov r9, rsi
    r9 = v2896;

    // 0x141e6119b: imul r10, r14
    r10 = v3247;

    // 0x141e611c0: mov r8, rsi
    r8 = v2896;

    // 0x141e611d3: imul r9, r14
    r9 = v3309;

    // 0x141e611f8: mov r8, rsi
    r8 = v2896;

    // 0x141e6120b: imul r9, r14
    r9 = v3371;

    // 0x141e6121f: mov rcx, qword ptr [rbp - 8]
    rcx = v3050;

    // 0x141e61234: mov r8, rsi
    r8 = v2896;

    // 0x141e61247: imul r9, r14
    r9 = v3435;

    // 0x141e612a4: mov r15, rbx
    r15 = v2844;

    // 0x141e612b2: mov rax, r14
    rax = v2890;

    // 0x141e612b5: imul rdi, r14
    rdi = v3557;

    // 0x141e612de: mov rdi, r13
    rdi = v2892;

    // 0x141e612e1: mov r14, qword ptr [rbp - 0x60]
    r14 = v2983;

    // 0x141e612e8: mov r8, rdi
    r8 = v3610;

    // 0x141e612fb: imul r10, rax
    r10 = v3630;

    // 0x141e612ff: mov rdx, rax
    rdx = v3559;

    // 0x141e61327: add r10, rcx
    r10 = t1;

    // 0x141e6132a: sub r13, r10
    r13 = t2;

    // 0x141e61337: add r11, r13
    r11 = t3;

    // 0x141e6133f: mov rcx, rax
    rcx = v3686;

    // 0x141e6134a: imul r11, r8
    r11 = v3706;

    // 0x141e6134e: add r11, r10
    r11 = t4;

    // 0x141e61362: mov r10, rdi
    r10 = v3610;

    // 0x141e61375: imul r11, r8
    r11 = v3782;

    // 0x141e613a0: imul r10, r8
    r10 = v3840;

    // 0x141e613dc: imul rax, rdx
    rax = v3907;

    // 0x141e61400: imul r8, rcx
    r8 = v3957;

    // 0x141e61437: add rax, rdi
    rax = v4033;

    // 0x141e61472: mov rax, qword ptr [rbp - 0x50]
    rax = v3009;

    // 0x141e61476: mov rdi, rax
    rdi = v4111;

    // 0x141e614a6: add r12, r8
    r12 = v4124;

    // 0x141e614a9: imul r11, rdx
    r11 = v4103;

    // 0x141e614de: mov r15, r12
    r15 = v4143;

    // 0x141e614eb: mov r8, r12
    r8 = v4143;

    // 0x141e6150c: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3567;

    // 0x141e6153e: mov r14, r12
    r14 = v4143;

    // 0x141e61545: mov r13, qword ptr [rbp - 0xa8]
    r13 = v2848;

    // 0x141e615c4: mov rax, rdx
    rax = v4523;

    // 0x141e615e4: mov r14, qword ptr [rbp - 0x10]
    r14 = v3686;

    // 0x141e615e8: imul rsi, r14
    rsi = v4569;

    // 0x141e61600: mov r9, qword ptr [rbp - 0x90]
    r9 = v3063;

    // 0x141e61607: mov rax, r9
    rax = v4614;

    // 0x141e6160a: xor rax, r8
    rax = t5;

    // 0x141e6160d: imul rax, r8
    rax = t6;

    // 0x141e61611: mov rcx, rax
    rcx = v4625;

    // 0x141e61614: shr rcx, 0x3c
    rcx = t7;

    // 0x141e61618: mov rdi, rax
    rdi = v4625;

    // 0x141e6161b: shr rdi, 0x20
    rdi = t8;

    // 0x141e6161f: shr rdi, cl
    rdi = t9;

    // 0x141e61622: xor rdi, rax
    rdi = t10;

    // 0x141e6162f: mov rsi, r9
    rsi = v4614;

    // 0x141e61632: mov rdx, r9
    rdx = v4614;

    // 0x141e61635: xor rsi, rax
    rsi = t11;

    // 0x141e61638: imul rsi, rax
    rsi = t12;

    // 0x141e6163c: mov rcx, rsi
    rcx = v4674;

    // 0x141e6163f: shr rcx, 0x3c
    rcx = t13;

    // 0x141e61643: mov r9, rsi
    r9 = v4674;

    // 0x141e61646: shr r9, 0x20
    r9 = t14;

    // 0x141e6164a: shr r9, cl
    r9 = t15;

    // 0x141e6164d: imul rdi, r8
    rdi = t16;

    // 0x141e61651: xor r9, rsi
    r9 = t17;

    // 0x141e61654: imul r9, rax
    r9 = t18;

    // 0x141e61658: xor rdi, r9
    rdi = t19;

    // 0x141e61665: mov rsi, rdx
    rsi = v4665;

    // 0x141e61668: xor rsi, rax
    rsi = t20;

    // 0x141e6166b: imul rsi, rax
    rsi = t21;

    // 0x141e6166f: mov rcx, rsi
    rcx = v4736;

    // 0x141e61672: shr rcx, 0x3c
    rcx = t22;

    // 0x141e61676: mov r8, rsi
    r8 = v4736;

    // 0x141e61679: shr r8, 0x20
    r8 = t23;

    // 0x141e6167d: shr r8, cl
    r8 = t24;

    // 0x141e6168a: add r11, rdi
    r11 = t25;

    // 0x141e6168d: xor r8, rsi
    r8 = t26;

    // 0x141e61690: imul r8, rax
    r8 = t27;

    // 0x141e61694: xor r8, r9
    r8 = t28;

    // 0x141e616a1: xor rax, r8
    rax = t29;

    // 0x141e616ae: mov rdi, rdx
    rdi = v4665;

    // 0x141e616b1: xor rdi, rsi
    rdi = t30;

    // 0x141e616b4: imul rdi, rsi
    rdi = t31;

    // 0x141e616b8: mov rcx, rdi
    rcx = v4813;

    // 0x141e616bb: shr rcx, 0x3c
    rcx = t32;

    // 0x141e616bf: mov r8, rdi
    r8 = v4813;

    // 0x141e616c2: shr r8, 0x20
    r8 = t33;

    // 0x141e616c6: shr r8, cl
    r8 = t34;

    // 0x141e616c9: xor r8, rdi
    r8 = t35;

    // 0x141e616cc: imul r8, rsi
    r8 = t36;

    // 0x141e616d0: xor r8, r9
    r8 = t37;

    // 0x141e616dd: xor rcx, r8
    rcx = t38;

    // 0x141e616e2: or rcx, rax
    rcx = t39;

    // 0x141e616e5: sete dil
    rdi = t40;

    // 0x141e616f3: mov rsi, rdx
    rsi = v4665;

    // 0x141e616f6: xor rsi, rax
    rsi = t41;

    // 0x141e616f9: imul rsi, rax
    rsi = t42;

    // 0x141e616fd: mov rcx, rsi
    rcx = v4896;

    // 0x141e61700: shr rcx, 0x3c
    rcx = t43;

    // 0x141e61704: mov r8, rsi
    r8 = v4896;

    // 0x141e61707: shr r8, 0x20
    r8 = t44;

    // 0x141e6170b: shr r8, cl
    r8 = t45;

    // 0x141e61718: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3009;

    // 0x141e6171c: mov r10, qword ptr [rbp - 8]
    r10 = v3742;

    // 0x141e61724: xor r8, rsi
    r8 = t46;

    // 0x141e61727: imul r8, rax
    r8 = t47;

    // 0x141e6172b: xor r8, r9
    r8 = t48;

    // 0x141e61745: mov rcx, qword ptr [rbp - 0x28]
    rcx = v3802;

    // 0x141e61752: sete al
    rax = t49;

    // 0x141e61755: and eax, edi
    rax = t50;

    // 0x141e61757: mov r10, rax
    r10 = v4977;

    // 0x141e61768: mov rax, rcx
    rax = v4970;

    // 0x141e6176b: mov rdx, rcx
    rdx = v4970;

    // 0x141e61775: mov rcx, rax
    rcx = v5010;

    // 0x141e6177c: mov rsi, rax
    rsi = v5010;

    // 0x141e61793: mov r9, rdx
    r9 = v5001;

    // 0x141e6179d: mov rcx, r9
    rcx = v5057;

    // 0x141e617a4: mov rax, r9
    rax = v5057;

    // 0x141e617c6: mov r8, rdx
    r8 = v5001;

    // 0x141e617d0: mov rcx, r8
    rcx = v5119;

    // 0x141e617d7: mov r9, r8
    r9 = v5119;

    // 0x141e617ee: mov rsi, rcx
    rsi = v5150;

    // 0x141e61816: imul r11, r10
    r11 = t51;

    // 0x141e6181a: mov r12, r13
    r12 = v4367;

    // 0x141e61820: mov r15, qword ptr [rbp - 0x20]
    r15 = v3642;

    // 0x141e61835: sub r9, r11
    r9 = t52;

    // 0x141e61838: imul r9, rcx
    r9 = v5238;

    // 0x141e6183c: mov rcx, rsi
    rcx = v5157;

    // 0x141e6184f: mov rdi, rdx
    rdi = v5001;

    // 0x141e61852: mov r10, rdx
    r10 = v5001;

    // 0x141e61860: mov rcx, rdi
    rcx = v5285;

    // 0x141e61867: mov r8, rdi
    r8 = v5285;

    // 0x141e61878: mov rsi, r15
    rsi = v5216;

    // 0x141e618a3: mov r8, rdx
    r8 = v5367;

    // 0x141e618b4: mov rsi, r10
    rsi = v5265;

    // 0x141e618be: mov rcx, rsi
    rcx = v5398;

    // 0x141e618c5: mov rdi, rsi
    rdi = v5398;

    // 0x141e618d9: add r9, r11
    r9 = t53;

    // 0x141e618dc: sub rdi, r9
    rdi = t54;

    // 0x141e618e9: add r15, rdi
    r15 = t55;

    // 0x141e618fa: mov r8, qword ptr [rbp - 0x88]
    r8 = v2970;

    // 0x141e61901: mov rdx, r8
    rdx = v5477;

    // 0x141e61904: xor rdx, rax
    rdx = t56;

    // 0x141e61907: imul rdx, rax
    rdx = t57;

    // 0x141e6190b: mov rcx, rdx
    rcx = v5488;

    // 0x141e6190e: shr rcx, 0x3c
    rcx = t58;

    // 0x141e61912: mov rsi, rdx
    rsi = v5488;

    // 0x141e61915: shr rsi, 0x20
    rsi = t59;

    // 0x141e61919: shr rsi, cl
    rsi = t60;

    // 0x141e6191c: add r15, r9
    r15 = v5445;

    // 0x141e6191f: xor rsi, rdx
    rsi = t61;

    // 0x141e61922: imul rsi, rax
    rsi = t62;

    // 0x141e61930: mov rdi, r8
    rdi = v5477;

    // 0x141e61933: mov r9, r8
    r9 = v5477;

    // 0x141e61936: xor rdi, rax
    rdi = t63;

    // 0x141e61939: imul rdi, rax
    rdi = t64;

    // 0x141e6193d: mov rcx, rdi
    rcx = v5549;

    // 0x141e61940: shr rcx, 0x3c
    rcx = t65;

    // 0x141e61944: mov rdx, rdi
    rdx = v5549;

    // 0x141e61947: shr rdx, 0x20
    rdx = t66;

    // 0x141e6194b: shr rdx, cl
    rdx = t67;

    // 0x141e6194e: xor rdx, rdi
    rdx = t68;

    // 0x141e61951: imul rdx, rax
    rdx = t69;

    // 0x141e61955: xor rsi, rdx
    rsi = t70;

    // 0x141e61962: xor rax, rsi
    rax = t71;

    // 0x141e6196f: xor r8, rdi
    r8 = t72;

    // 0x141e61972: imul r8, rdi
    r8 = t73;

    // 0x141e61976: mov rcx, r8
    rcx = v5614;

    // 0x141e61979: shr rcx, 0x3c
    rcx = t74;

    // 0x141e6197d: mov rsi, r8
    rsi = v5614;

    // 0x141e61980: shr rsi, 0x20
    rsi = t75;

    // 0x141e61984: shr rsi, cl
    rsi = t76;

    // 0x141e61987: xor rsi, r8
    rsi = t77;

    // 0x141e6198a: imul rsi, rdi
    rsi = t78;

    // 0x141e6198e: xor rsi, rdx
    rsi = t79;

    // 0x141e6199b: mov r8, r9
    r8 = v5540;

    // 0x141e6199e: mov r11, r9
    r11 = v5540;

    // 0x141e619a1: xor r8, rdi
    r8 = t80;

    // 0x141e619a4: imul r8, rdi
    r8 = t81;

    // 0x141e619a8: mov rcx, r8
    rcx = v5674;

    // 0x141e619ab: shr rcx, 0x3c
    rcx = t82;

    // 0x141e619af: mov r9, r8
    r9 = v5674;

    // 0x141e619b2: shr r9, 0x20
    r9 = t83;

    // 0x141e619b6: shr r9, cl
    r9 = t84;

    // 0x141e619c3: xor rcx, rsi
    rcx = t85;

    // 0x141e619c6: or rcx, rax
    rcx = t86;

    // 0x141e619c9: xor r9, r8
    r9 = t87;

    // 0x141e619cc: imul r9, rdi
    r9 = t88;

    // 0x141e619d0: xor r9, rdx
    r9 = t89;

    // 0x141e619dd: xor rsi, r9
    rsi = t90;

    // 0x141e619e0: mov r10, r14
    r10 = v4587;

    // 0x141e619f3: sub rax, r15
    rax = t91;

    // 0x141e619fd: imul rax, rdi
    rax = v5759;

    // 0x141e61a03: or rsi, rcx
    rsi = t92;

    // 0x141e61a06: sete dil
    rdi = t93;

    // 0x141e61a0a: mov r9, rdi
    r9 = v5798;

    // 0x141e61a17: mov rdi, r11
    rdi = v5665;

    // 0x141e61a1a: xor rdi, rsi
    rdi = t94;

    // 0x141e61a1d: imul rdi, rsi
    rdi = t95;

    // 0x141e61a21: mov rcx, rdi
    rcx = v5813;

    // 0x141e61a24: shr rcx, 0x3c
    rcx = t96;

    // 0x141e61a28: mov r8, rdi
    r8 = v5813;

    // 0x141e61a2b: shr r8, 0x20
    r8 = t97;

    // 0x141e61a2f: shr r8, cl
    r8 = t98;

    // 0x141e61a32: and r9d, r10d
    r9 = t99;

    // 0x141e61a35: mov r10, r9
    r10 = v5843;

    // 0x141e61a3c: xor r8, rdi
    r8 = t100;

    // 0x141e61a3f: imul r8, rsi
    r8 = t101;

    // 0x141e61a43: xor r8, rdx
    r8 = t102;

    // 0x141e61a4d: mov rsi, r8
    rsi = v5874;

    // 0x141e61a50: sub rsi, r15
    rsi = t103;

    // 0x141e61a53: sub rsi, rax
    rsi = t104;

    // 0x141e61a60: mov r9, qword ptr [rbp - 0x38]
    r9 = v2957;

    // 0x141e61a64: mov r8, r9
    r8 = v5912;

    // 0x141e61a67: xor r8, rdi
    r8 = t105;

    // 0x141e61a6a: imul r8, rdi
    r8 = t106;

    // 0x141e61a6e: mov rcx, r8
    rcx = v5923;

    // 0x141e61a71: shr rcx, 0x3c
    rcx = t107;

    // 0x141e61a75: mov rbx, r8
    rbx = v5923;

    // 0x141e61a78: shr rbx, 0x20
    rbx = t108;

    // 0x141e61a7c: shr rbx, cl
    rbx = t109;

    // 0x141e61a89: add rdx, rsi
    rdx = t110;

    // 0x141e61a8c: xor rbx, r8
    rbx = t111;

    // 0x141e61a8f: imul rbx, rdi
    rbx = t112;

    // 0x141e61a9d: mov r8, r9
    r8 = v5912;

    // 0x141e61aa0: xor r8, rdi
    r8 = t113;

    // 0x141e61aa3: imul r8, rdi
    r8 = t114;

    // 0x141e61aa7: mov rcx, r8
    rcx = v5984;

    // 0x141e61aaa: shr rcx, 0x3c
    rcx = t115;

    // 0x141e61aae: mov rsi, r8
    rsi = v5984;

    // 0x141e61ab1: shr rsi, 0x20
    rsi = t116;

    // 0x141e61ab5: shr rsi, cl
    rsi = t117;

    // 0x141e61ab8: xor rsi, r8
    rsi = t118;

    // 0x141e61abb: imul rsi, rdi
    rsi = t119;

    // 0x141e61abf: xor rsi, rbx
    rsi = t120;

    // 0x141e61acc: mov r8, r9
    r8 = v5912;

    // 0x141e61acf: mov r11, r9
    r11 = v5912;

    // 0x141e61ad2: xor r8, rdi
    r8 = t121;

    // 0x141e61ad5: imul r8, rdi
    r8 = t122;

    // 0x141e61ad9: mov rcx, r8
    rcx = v6044;

    // 0x141e61adc: shr rcx, 0x3c
    rcx = t123;

    // 0x141e61ae0: mov r9, r8
    r9 = v6044;

    // 0x141e61ae3: shr r9, 0x20
    r9 = t124;

    // 0x141e61ae7: shr r9, cl
    r9 = t125;

    // 0x141e61af4: xor rcx, rsi
    rcx = t126;

    // 0x141e61af7: xor r9, r8
    r9 = t127;

    // 0x141e61afa: imul r9, rdi
    r9 = t128;

    // 0x141e61afe: xor r9, rbx
    r9 = t129;

    // 0x141e61b0b: xor rdi, r9
    rdi = t130;

    // 0x141e61b0e: or rdi, rcx
    rdi = t131;

    // 0x141e61b1b: mov r8, r11
    r8 = v6035;

    // 0x141e61b1e: mov r13, r11
    r13 = v6035;

    // 0x141e61b21: xor r8, rsi
    r8 = t132;

    // 0x141e61b24: imul r8, rsi
    r8 = t133;

    // 0x141e61b28: mov rcx, r8
    rcx = v6129;

    // 0x141e61b2b: shr rcx, 0x3c
    rcx = t134;

    // 0x141e61b2f: mov r9, r8
    r9 = v6129;

    // 0x141e61b32: shr r9, 0x20
    r9 = t135;

    // 0x141e61b36: shr r9, cl
    r9 = t136;

    // 0x141e61b39: xor r9, r8
    r9 = t137;

    // 0x141e61b3c: imul r9, rsi
    r9 = t138;

    // 0x141e61b40: xor r9, rbx
    r9 = t139;

    // 0x141e61b4d: xor rcx, r9
    rcx = t140;

    // 0x141e61b50: imul rdx, r10
    rdx = t141;

    // 0x141e61b54: mov r10, qword ptr [rbp - 0x18]
    r10 = v3986;

    // 0x141e61b5e: lea r11, [rax + rdx]
    r11 = t142;

    // 0x141e61b62: add r11, r15
    r11 = t143;

    // 0x141e61b6f: sub rsi, r11
    rsi = t144;

    // 0x141e61b81: or rcx, rdi
    rcx = t145;

    // 0x141e61b84: sete r8b
    r8 = t146;

    // 0x141e61b88: mov r14, r8
    r14 = v6251;

    // 0x141e61b95: mov r8, r13
    r8 = v6120;

    // 0x141e61b98: xor r8, rdi
    r8 = t147;

    // 0x141e61b9b: imul r8, rdi
    r8 = t148;

    // 0x141e61b9f: mov rcx, r8
    rcx = v6266;

    // 0x141e61ba2: shr rcx, 0x3c
    rcx = t149;

    // 0x141e61ba6: mov r9, r8
    r9 = v6266;

    // 0x141e61ba9: shr r9, 0x20
    r9 = t150;

    // 0x141e61bad: shr r9, cl
    r9 = t151;

    // 0x141e61bb7: xor r9, r8
    r9 = t152;

    // 0x141e61bba: imul r9, rdi
    r9 = t153;

    // 0x141e61bbe: xor r9, rbx
    r9 = t154;

    // 0x141e61bc1: sub r9, r15
    r9 = t155;

    // 0x141e61bc4: sub r9, rax
    r9 = t156;

    // 0x141e61bc7: sub r9, rdx
    r9 = t157;

    // 0x141e61bca: sub r9, rsi
    r9 = v6347;

    // 0x141e61bd7: add rax, r9
    rax = t158;

    // 0x141e61bda: add r11, qword ptr [rbp - 0xa0]
    r11 = t159;

    // 0x141e61be1: add r11, rsi
    r11 = v6373;

    // 0x141e61bf2: add r11, rcx
    r11 = t160;

    // 0x141e61bf5: add r11, rax
    r11 = v6395;

    // 0x141e61c05: mov r14, qword ptr [rbp - 0xe0]
    r14 = v2818;

    // 0x141e61c0c: mov ecx, r14d
    rcx = t161;

    // 0x141e61c0f: and ecx, r10d
    rcx = t162;

    // 0x141e61c17: mov eax, r14d
    rax = t163;

    // 0x141e61c1a: and eax, esi
    rax = t164;

    // 0x141e61c1c: add eax, eax
    rax = t165;

    // 0x141e61c1e: add esi, r14d
    rsi = t166;

    // 0x141e61c21: and esi, r10d
    rsi = t167;

    // 0x141e61c24: neg eax
    rax = t168;

    // 0x141e61c26: lea ebx, [r14 + rax]
    rbx = t169;

    // 0x141e61c2a: add ebx, 0x179d4
    rbx = t170;

    // 0x141e61c30: and ebx, r10d
    rbx = t171;

    // 0x141e61c33: mov rdx, r14
    rdx = v6424;

    // 0x141e61c36: shr rdx, 0x15
    rdx = t172;

    // 0x141e61c3a: mov r9d, edx
    r9 = t173;

    // 0x141e61c3d: and r9d, r10d
    r9 = t174;

    // 0x141e61c40: mov rax, r14
    rax = v6424;

    // 0x141e61c43: shr rax, 0x14
    rax = t175;

    // 0x141e61c47: and eax, 0x139450
    rax = t176;

    // 0x141e61c51: seta r8b
    r8 = t177;

    // 0x141e61c57: adc edx, 0x9ca28
    rdx = t178;

    // 0x141e61c5d: mov ecx, edx
    rcx = t178;

    // 0x141e61c5f: sub ecx, eax
    rcx = t179;

    // 0x141e61c61: sub ecx, r8d
    rcx = t180;

    // 0x141e61c64: mov r11d, ecx
    r11 = t180;

    // 0x141e61c67: shl rcx, 0x15
    rcx = t181;

    // 0x141e61c6b: or rbx, rcx
    rbx = t182;

    // 0x141e61c6e: and r11d, r10d
    r11 = t183;

    // 0x141e61c71: mov r15, r14
    r15 = v6424;

    // 0x141e61c74: shr r15, 0x2a
    r15 = t184;

    // 0x141e61c78: mov r13d, r15d
    r13 = t185;

    // 0x141e61c7b: and r13d, r10d
    r13 = t186;

    // 0x141e61c7e: mov rsi, r14
    rsi = v6424;

    // 0x141e61c81: shr rsi, 0x29
    rsi = t187;

    // 0x141e61c85: and esi, 0x19305e
    rsi = t188;

    // 0x141e61c8b: and edx, r10d
    rdx = t189;

    // 0x141e61c93: seta dil
    rdi = t190;

    // 0x141e61c97: or eax, r8d
    rax = t191;

    // 0x141e61c9a: neg eax
    rax = t192;

    // 0x141e61ca3: sete cl
    rcx = t193;

    // 0x141e61ca6: mov eax, ecx
    rax = t194;

    // 0x141e61ca8: and eax, r8d
    rax = t195;

    // 0x141e61cab: or eax, edi
    rax = t196;

    // 0x141e61cb0: adc r15d, 0x1c982f
    r15 = t197;

    // 0x141e61cc1: and rdx, rbx
    rdx = t198;

    // 0x141e61cc4: mov r11d, r15d
    r11 = t197;

    // 0x141e61cc7: sub r11d, esi
    r11 = t199;

    // 0x141e61cca: sub r11d, eax
    r11 = t200;

    // 0x141e61ccd: mov r9d, r11d
    r9 = t200;

    // 0x141e61cd0: shl r11, 0x2a
    r11 = t201;

    // 0x141e61cd4: or rdx, r11
    rdx = t202;

    // 0x141e61cd7: mov r11, r14
    r11 = v6424;

    // 0x141e61cda: shr r11, 0x3e
    r11 = t203;

    // 0x141e61cde: mov rbx, r14
    rbx = v6424;

    // 0x141e61ce1: shr rbx, 0x3f
    rbx = t204;

    // 0x141e61ce5: xor ebx, r11d
    rbx = t205;

    // 0x141e61ce8: and r9d, r10d
    r9 = t206;

    // 0x141e61ceb: and r15d, r10d
    r15 = t207;

    // 0x141e61cf5: xor bl, r10b
    rbx = t208;

    // 0x141e61cfb: seta r11b
    r11 = t209;

    // 0x141e61cff: xor r11b, bl
    r11 = t210;

    // 0x141e61d02: and cl, r8b
    rcx = t211;

    // 0x141e61d05: or dil, cl
    rdi = t212;

    // 0x141e61d08: or eax, esi
    rax = t213;

    // 0x141e61d0a: neg eax
    rax = t214;

    // 0x141e61d11: sete al
    rax = t215;

    // 0x141e61d14: and al, dil
    rax = t216;

    // 0x141e61d1a: seta cl
    rcx = t217;

    // 0x141e61d1d: or cl, al
    rcx = t218;

    // 0x141e61d1f: xor cl, r11b
    rcx = t219;

    // 0x141e61d22: not cl
    rcx = t220;

    // 0x141e61d24: movzx eax, cl
    rax = t221;

    // 0x141e61d27: shl rax, 0x3f
    rax = t222;

    // 0x141e61d2b: btr rdx, 0x3f
    rdx = t223;

    // 0x141e61d30: or rdx, rax
    rdx = t224;

    // 0x141e61d33: mov r11, r14
    r11 = v6424;

    // 0x141e61d36: sub r11, rdx
    r11 = t225;

    // 0x141e61d39: mov rsi, r11
    rsi = v6967;

    // 0x141e61d3c: mov r9, qword ptr [rbp - 0x80]
    r9 = v4977;

    // 0x141e61d40: imul rsi, r9
    rsi = t226;

    // 0x141e61d44: add rdx, rsi
    rdx = t227;

    // 0x141e61d47: mov rdi, qword ptr [rbp - 0x40]
    rdi = v4143;

    // 0x141e61d56: sub rdi, rdx
    rdi = t228;

    // 0x141e61d59: add rdi, rax
    rdi = t229;

    // 0x141e61d5c: mov r13, qword ptr [rbp - 0x78]
    r13 = v5367;

    // 0x141e61d60: mov r8, r13
    r8 = v7018;

    // 0x141e61d63: mov r15, qword ptr [rbp - 0x28]
    r15 = v5218;

    // 0x141e61d67: or r8, r15
    r8 = v7022;

    // 0x141e61d6e: mov rcx, r12
    rcx = v5212;

    // 0x141e61d77: mov r12, qword ptr [rbp - 8]
    r12 = v5001;

    // 0x141e61d7b: mov rax, r12
    rax = v7059;

    // 0x141e61d7e: shr rax, cl
    rax = v7061;

    // 0x141e61d81: sub rax, rdx
    rax = t230;

    // 0x141e61d84: imul rax, r8
    rax = v7070;

    // 0x141e61d88: add rdx, rax
    rdx = t231;

    // 0x141e61d8b: sub rdi, rax
    rdi = t232;

    // 0x141e61d8e: add rax, rsi
    rax = t233;

    // 0x141e61d91: sub r11, rax
    r11 = t234;

    // 0x141e61d94: mov rax, rdi
    rax = v7090;

    // 0x141e61d97: mov r8, qword ptr [rbp - 0x70]
    r8 = v5767;

    // 0x141e61d9b: imul rax, r8
    rax = v7114;

    // 0x141e61d9f: add rdx, rax
    rdx = t235;

    // 0x141e61da2: sub r11, rax
    r11 = t236;

    // 0x141e61da5: mov rax, qword ptr [rbp - 0x18]
    rax = v6295;

    // 0x141e61da9: or rax, qword ptr [rbp - 0x20]
    rax = v5843;

    // 0x141e61dad: mov rcx, rax
    rcx = v7140;

    // 0x141e61db0: mov rbx, qword ptr [rbp - 0x10]
    rbx = v6220;

    // 0x141e61db4: or rcx, rbx
    rcx = v7147;

    // 0x141e61db7: imul r11, rcx
    r11 = t237;

    // 0x141e61dbb: add r11, rdx
    r11 = t238;

    // 0x141e61dbe: mov rdx, qword ptr [rbp - 0xb8]
    rdx = v5343;

    // 0x141e61dcc: mov rsi, qword ptr [rbp - 0x58]
    rsi = v2831;

    // 0x141e61dd0: mov rdi, qword ptr [rbp - 0xf8]
    rdi = v3037;

    // 0x141e61dd7: sub rsi, rdi
    rsi = t239;

    // 0x141e61dda: mov rcx, r8
    rcx = v7116;

    // 0x141e61ddd: or rcx, rbx
    rcx = v7191;

    // 0x141e61df7: mov r8, qword ptr [rbp - 0x48]
    r8 = v3860;

    // 0x141e61e06: or rcx, rax
    rcx = t240;

    // 0x141e61e11: or rdx, rcx
    rdx = v7235;

    // 0x141e61e18: mov rax, rsi
    rax = v7183;

    // 0x141e61e1b: imul rax, rdx
    rax = t241;

    // 0x141e61e1f: add rax, rdi
    rax = t242;

    // 0x141e61e26: mov rdi, r15
    rdi = v7022;

    // 0x141e61e29: or rdi, r9
    rdi = t243;

    // 0x141e61e2c: or rdi, rcx
    rdi = t244;

    // 0x141e61e2f: mov rax, qword ptr [rbp - 0x88]
    rax = v2970;

    // 0x141e61e36: sub rax, r14
    rax = t245;

    // 0x141e61e39: or rdi, r13
    rdi = v7310;

    // 0x141e61e3c: imul rdi, rax
    rdi = t246;

    // 0x141e61e40: add rdi, r14
    rdi = t247;

    // 0x141e61e43: mov rcx, r12
    rcx = v7059;

    // 0x141e61e48: mov r14, qword ptr [rbp - 0x38]
    r14 = v2957;

    // 0x141e61e4c: or eax, r14d
    rax = t248;

    // 0x141e61e4f: lea edx, [r12 + r14]
    rdx = t249;

    // 0x141e61e53: mov rsi, r12
    rsi = v7059;

    // 0x141e61e56: mov ecx, edx
    rcx = t249;

    // 0x141e61e58: sub edx, eax
    rdx = t250;

    // 0x141e61e60: mov r8d, r14d
    r8 = t251;

    // 0x141e61e63: and r8d, r13d
    r8 = t252;

    // 0x141e61e66: and ecx, r13d
    rcx = t253;

    // 0x141e61e69: and edx, r13d
    rdx = t254;

    // 0x141e61e6c: mov r9, r12
    r9 = v7059;

    // 0x141e61e73: mov r10, r14
    r10 = v7350;

    // 0x141e61e76: shr r10, 0x1f
    r10 = t255;

    // 0x141e61e7a: mov r12d, r10d
    r12 = t256;

    // 0x141e61e7d: and r12d, r13d
    r12 = t257;

    // 0x141e61e80: lea eax, [r9 + r10]
    rax = t258;

    // 0x141e61e84: or r10d, r9d
    r10 = t259;

    // 0x141e61e8c: seta bl
    rbx = t260;

    // 0x141e61e94: seta r8b
    r8 = t261;

    // 0x141e61e98: add eax, ebx
    rax = t262;

    // 0x141e61e9a: mov ecx, eax
    rcx = t262;

    // 0x141e61e9c: and ecx, r13d
    rcx = t263;

    // 0x141e61e9f: sub eax, r10d
    rax = t264;

    // 0x141e61ea2: sub eax, r8d
    rax = t265;

    // 0x141e61ea5: and r13d, eax
    r13 = t266;

    // 0x141e61ea8: shl rax, 0x1f
    rax = t267;

    // 0x141e61eac: or rdx, rax
    rdx = t268;

    // 0x141e61eaf: shr r14, 0x3e
    r14 = t269;

    // 0x141e61ec1: or al, r14b
    rax = t270;

    // 0x141e61ec7: seta r12b
    r12 = t271;

    // 0x141e61ed5: mov r15, qword ptr [rbp - 0xf0]
    r15 = v4045;

    // 0x141e61edc: mov r14, qword ptr [rbp - 0xd8]
    r14 = v4593;

    // 0x141e61ee7: add r9d, ebx
    r9 = t272;

    // 0x141e61ef1: sete sil
    rsi = t273;

    // 0x141e61ef5: and bl, sil
    rbx = t274;

    // 0x141e61ef8: or bl, r12b
    rbx = t275;

    // 0x141e61efe: mov r12, qword ptr [rbp - 0x110]
    r12 = v2846;

    // 0x141e61f05: mov r14, qword ptr [rbp - 0xb0]
    r14 = v6403;

    // 0x141e61f15: mov rcx, qword ptr [rbp - 0x58]
    rcx = v7282;

    // 0x141e61f1e: seta cl
    rcx = t276;

    // 0x141e61f29: add r10d, r8d
    r10 = t277;

    // 0x141e61f2c: neg r10d
    r10 = t278;

    // 0x141e61f36: sete sil
    rsi = t279;

    // 0x141e61f3a: mov rdi, qword ptr [rbp - 8]
    rdi = v7556;

    // 0x141e61f3e: add dil, byte ptr [rbp - 0x38]
    rdi = t280;

    // 0x141e61f42: add dil, bl
    rdi = t281;

    // 0x141e61f45: and r8b, sil
    r8 = t282;

    // 0x141e61f48: or r8b, cl
    r8 = t283;

    // 0x141e61f4b: add r8b, al
    r8 = t284;

    // 0x141e61f4e: sub dil, r8b
    rdi = t285;

    // 0x141e61f5b: and rax, rdx
    rax = t286;

    // 0x141e61f5e: movzx ecx, dil
    rcx = t287;

    // 0x141e61f62: shl rcx, 0x3e
    rcx = t288;

    // 0x141e61f66: or rax, rcx
    rax = t289;

    // 0x141e61f69: mov rcx, qword ptr [rbp - 0x120]
    rcx = v2996;

    // 0x141e61f70: sub rcx, rax
    rcx = t290;

    // 0x141e61f73: mov r13, qword ptr [rbp - 0x30]
    r13 = v7258;

    // 0x141e61f77: imul rcx, r13
    rcx = t291;

    // 0x141e61f7b: add rcx, rax
    rcx = t292;

    // 0x141e61f86: mov rsi, qword ptr [rbp - 0x50]
    rsi = v3009;

    // 0x141e61fa8: mov r11, qword ptr [rbp - 0x80]
    r11 = v4977;

    // 0x141e61fac: imul rdx, r11
    rdx = t293;

    // 0x141e61fba: add rax, rdx
    rax = t294;

    // 0x141e61fbd: imul rax, qword ptr [rbp - 0x28]
    rax = v7869;

    // 0x141e61fc2: sub rdx, rax
    rdx = t295;

    // 0x141e61fcf: add rdi, rdx
    rdi = t296;

    // 0x141e61fd7: sub rdx, rdi
    rdx = v7881;

    // 0x141e61fe4: add r8, rdx
    r8 = t297;

    // 0x141e61fe7: mov r10, qword ptr [rbp - 0x70]
    r10 = v5767;

    // 0x141e61feb: imul r8, r10
    r8 = v7913;

    // 0x141e61fef: sub rdx, r8
    rdx = t298;

    // 0x141e61ffc: lea r9, [rdx + rcx]
    r9 = t299;

    // 0x141e62000: add r9, 0xb636c
    r9 = t300;

    // 0x141e62007: mov rcx, qword ptr [rbp - 0x20]
    rcx = v5843;

    // 0x141e6200b: imul r9, rcx
    r9 = t301;

    // 0x141e6200f: or rcx, r10
    rcx = t302;

    // 0x141e62012: mov r10, qword ptr [rbp - 0x118]
    r10 = v3506;

    // 0x141e62020: mov r15, qword ptr [rbp - 0x40]
    r15 = v7024;

    // 0x141e62024: or r15, r11
    r15 = t303;

    // 0x141e62027: imul r15, rsi
    r15 = t304;

    // 0x141e6202b: sub r10, r15
    r10 = t305;

    // 0x141e6202e: add r10, qword ptr [rbp - 0xe8]
    r10 = t306;

    // 0x141e62035: imul r10, rcx
    r10 = t307;

    // 0x141e62039: mov rbx, qword ptr [rbp - 0x18]
    rbx = v6295;

    // 0x141e6203d: or rbx, qword ptr [rbp - 0x10]
    rbx = v6220;

    // 0x141e62041: mov rcx, rsi
    rcx = v7851;

    // 0x141e62044: sub rcx, r15
    rcx = t308;

    // 0x141e62047: add r15, qword ptr [rbp - 0x98]
    r15 = t309;

    // 0x141e6204e: sub rcx, r10
    rcx = t310;

    // 0x141e62051: add r15, r10
    r15 = t311;

    // 0x141e62058: add r15, rcx
    r15 = v8038;

    // 0x141e62063: mov rcx, qword ptr [rbp - 0x128]
    rcx = v3024;

    // 0x141e6206a: mov rsi, qword ptr [rbp - 0x130]
    rsi = v3076;

    // 0x141e62071: sub rsi, rcx
    rsi = t312;

    // 0x141e62078: add rsi, rcx
    rsi = v8069;

    // 0x141e62083: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3063;

    // 0x141e6208a: mov rsi, qword ptr [rbp - 0x48]
    rsi = v7220;

    // 0x141e6208e: sub rcx, rsi
    rcx = t313;

    // 0x141e62091: imul rcx, r13
    rcx = t314;

    // 0x141e62095: add rcx, rsi
    rcx = t315;

    // 0x141e620c3: add rcx, qword ptr [rbp - 0xd0]
    rcx = t316;

    // 0x141e620dc: imul rcx, r11
    rcx = t317;

    // 0x141e620e0: sub rdx, r9
    rdx = t318;

    // 0x141e620ed: add rsi, rdx
    rsi = t319;

    // 0x141e620f4: add rcx, qword ptr [rbp - 0x60]
    rcx = t320;

    // 0x141e620f8: add rcx, rax
    rcx = t321;

    // 0x141e620fb: add rcx, rdi
    rcx = v8217;

    // 0x141e620fe: add rcx, r8
    rcx = t322;

    // 0x141e62101: add rcx, r9
    rcx = t323;

    // 0x141e62104: add rcx, rsi
    rcx = v8241;

    // 0x141e62111: add rax, rcx
    rax = t324;

    // 0x141e62114: add rax, r14
    rax = t325;

    // 0x141e6211e: pop rbp
    rbp = v2057;

    // 0x14047c3fb: mov rsp, r12
    rsp = v7650;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7162;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7676;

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
    rsi = v7338;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7820;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v8050;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8085;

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
    rdx = v8120;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14047c40b: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t326;
    *(uint8_t*)0x7fff001fee4e = t327;
    *(uint8_t*)0x7fff001fee4d = t328;
    *(uint8_t*)0x7fff001fee4c = t329;
    *(uint8_t*)0x7fff001fee4b = t330;
    *(uint8_t*)0x7fff001fee4a = t331;
    *(uint8_t*)0x7fff001fee49 = t332;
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
    *(uint8_t*)0x7fff001fee77 = t333;
    *(uint8_t*)0x7fff001fee76 = t334;
    *(uint8_t*)0x7fff001fee75 = t335;
    *(uint8_t*)0x7fff001fee74 = t336;
    *(uint8_t*)0x7fff001fee73 = t337;
    *(uint8_t*)0x7fff001fee72 = t338;
    *(uint8_t*)0x7fff001fee71 = t339;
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

    // 0x14038d07e: mov qword ptr [rsp + 0x50], r12
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x60;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x4;
    *(uint64_t*)0x7fff001fee88 = 0x600000000400;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t340;
    *(uint8_t*)0x7fff001fee96 = t341;
    *(uint8_t*)0x7fff001fee95 = t342;
    *(uint8_t*)0x7fff001fee94 = t343;
    *(uint8_t*)0x7fff001fee93 = t344;
    *(uint8_t*)0x7fff001fee92 = t345;
    *(uint8_t*)0x7fff001fee91 = t346;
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
    *(uint8_t*)0x7fff001feecf = t347;
    *(uint8_t*)0x7fff001feece = t348;
    *(uint8_t*)0x7fff001feecd = t349;
    *(uint8_t*)0x7fff001feecc = t350;
    *(uint8_t*)0x7fff001feecb = t351;
    *(uint8_t*)0x7fff001feeca = t352;
    *(uint8_t*)0x7fff001feec9 = t353;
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
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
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
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t354;
    *(uint8_t*)0x7fff001fee26 = t355;
    *(uint8_t*)0x7fff001fee25 = t356;
    *(uint8_t*)0x7fff001fee24 = t357;
    *(uint8_t*)0x7fff001fee23 = t358;
    *(uint8_t*)0x7fff001fee22 = t359;
    *(uint8_t*)0x7fff001fee21 = t360;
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
    *(uint8_t*)0x7fff001fef2f = t361;
    *(uint8_t*)0x7fff001fef2e = t362;
    *(uint8_t*)0x7fff001fef2d = t363;
    *(uint8_t*)0x7fff001fef2c = t364;
    *(uint8_t*)0x7fff001fef2b = t365;
    *(uint8_t*)0x7fff001fef2a = t366;
    *(uint8_t*)0x7fff001fef29 = t367;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t368;
    *(uint8_t*)0x7fff001fef3e = t369;
    *(uint8_t*)0x7fff001fef3d = t370;
    *(uint8_t*)0x7fff001fef3c = t371;
    *(uint8_t*)0x7fff001fef3b = t372;
    *(uint8_t*)0x7fff001fef3a = t373;
    *(uint8_t*)0x7fff001fef39 = t374;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t375;
    *(uint8_t*)0x7fff001fef46 = t376;
    *(uint8_t*)0x7fff001fef45 = t377;
    *(uint8_t*)0x7fff001fef44 = t378;
    *(uint8_t*)0x7fff001fef43 = t379;
    *(uint8_t*)0x7fff001fef42 = t380;
    *(uint8_t*)0x7fff001fef41 = t381;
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
    *(uint8_t*)0x7fff001fef67 = t382;
    *(uint8_t*)0x7fff001fef66 = t383;
    *(uint8_t*)0x7fff001fef65 = t384;
    *(uint8_t*)0x7fff001fef64 = t385;
    *(uint8_t*)0x7fff001fef63 = t386;
    *(uint8_t*)0x7fff001fef62 = t387;
    *(uint8_t*)0x7fff001fef61 = t388;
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
    *(uint8_t*)0x7fff001fef97 = t389;
    *(uint8_t*)0x7fff001fef96 = t390;
    *(uint8_t*)0x7fff001fef95 = t391;
    *(uint8_t*)0x7fff001fef94 = t392;
    *(uint8_t*)0x7fff001fef93 = t393;
    *(uint8_t*)0x7fff001fef92 = t394;
    *(uint8_t*)0x7fff001fef91 = t395;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t396;
    *(uint8_t*)0x7fff001fef9e = t397;
    *(uint8_t*)0x7fff001fef9d = t398;
    *(uint8_t*)0x7fff001fef9c = t399;
    *(uint8_t*)0x7fff001fef9b = t400;
    *(uint8_t*)0x7fff001fef9a = t401;
    *(uint8_t*)0x7fff001fef99 = t402;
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
    *(uint8_t*)0x7fff001fefb7 = t403;
    *(uint8_t*)0x7fff001fefb6 = t404;
    *(uint8_t*)0x7fff001fefb5 = t405;
    *(uint8_t*)0x7fff001fefb4 = t406;
    *(uint8_t*)0x7fff001fefb3 = t407;
    *(uint8_t*)0x7fff001fefb2 = t408;
    *(uint8_t*)0x7fff001fefb1 = t409;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x14038d162: movups xmmword ptr [rsp + 0x190], xmm13
    *(uint8_t*)0x7fff001fefd7 = 0x0;
    *(uint8_t*)0x7fff001fefd6 = 0x0;
    *(uint8_t*)0x7fff001fefd5 = 0x0;
    *(uint8_t*)0x7fff001fefd4 = 0x0;
    *(uint8_t*)0x7fff001fefd3 = 0x0;
    *(uint8_t*)0x7fff001fefd2 = 0x0;
    *(uint8_t*)0x7fff001fefd1 = 0x0;
    *(uint8_t*)0x7fff001fefd0 = 0x0;
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x14047aaf0: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14118c921: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14118c92f: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2729;

    // 0x14118c944: mov qword ptr [r12 + 0x1a0], rdx
    *(uint64_t*)0x7fff001fefe0 = v2744;

    // 0x141e60fd4: push rbp
    *(uint8_t*)0x7fff001fee37 = t382;
    *(uint8_t*)0x7fff001fee36 = t383;
    *(uint8_t*)0x7fff001fee35 = t384;
    *(uint8_t*)0x7fff001fee34 = t385;
    *(uint8_t*)0x7fff001fee33 = t386;
    *(uint8_t*)0x7fff001fee32 = t387;
    *(uint8_t*)0x7fff001fee31 = t388;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x141e60fe3: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x9c;
    *(uint8_t*)0x7fff001fed96 = 0x30;
    *(uint8_t*)0x7fff001fed95 = 0x5a;
    *(uint8_t*)0x7fff001fed94 = 0x92;
    *(uint8_t*)0x7fff001fed93 = 0x4d;
    *(uint8_t*)0x7fff001fed92 = 0xd5;
    *(uint8_t*)0x7fff001fed91 = 0x38;
    *(uint64_t*)0x7fff001fed90 = v2805;

    // 0x141e60fef: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = t410;
    *(uint8_t*)0x7fff001fed56 = t411;
    *(uint8_t*)0x7fff001fed55 = t412;
    *(uint8_t*)0x7fff001fed54 = t413;
    *(uint8_t*)0x7fff001fed53 = t414;
    *(uint8_t*)0x7fff001fed52 = t415;
    *(uint8_t*)0x7fff001fed51 = t416;
    *(uint64_t*)0x7fff001fed50 = v2818;

    // 0x141e60ffb: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t417;
    *(uint8_t*)0x7fff001fedde = t418;
    *(uint8_t*)0x7fff001feddd = t419;
    *(uint8_t*)0x7fff001feddc = t420;
    *(uint8_t*)0x7fff001feddb = t421;
    *(uint8_t*)0x7fff001fedda = t422;
    *(uint8_t*)0x7fff001fedd9 = t423;
    *(uint64_t*)0x7fff001fedd8 = v2831;

    // 0x141e61029: cmp r12, rax
    *(bytes<0>*)<sym> = 0x309f7aab54a330d7;

    // 0x141e6103d: cmp r12, rax
    *(bytes<0>*)<sym> = 0x309f7aab54a330d8;

    // 0x141e61072: mov qword ptr [rbp - 0x110], r10
    *(uint8_t*)0x7fff001fed27 = 0x0;
    *(uint8_t*)0x7fff001fed26 = 0x0;
    *(uint8_t*)0x7fff001fed25 = 0x7f;
    *(uint8_t*)0x7fff001fed24 = 0xff;
    *(uint8_t*)0x7fff001fed23 = 0x0;
    *(uint8_t*)0x7fff001fed22 = 0x1f;
    *(uint8_t*)0x7fff001fed21 = 0xee;
    *(uint64_t*)0x7fff001fed20 = v2846;

    // 0x141e6107d: mov qword ptr [rbp - 0x38], rcx
    *(uint8_t*)0x7fff001fedff = t424;
    *(uint8_t*)0x7fff001fedfe = t425;
    *(uint8_t*)0x7fff001fedfd = t426;
    *(uint8_t*)0x7fff001fedfc = t427;
    *(uint8_t*)0x7fff001fedfb = t428;
    *(uint8_t*)0x7fff001fedfa = t429;
    *(uint8_t*)0x7fff001fedf9 = t430;
    *(uint64_t*)0x7fff001fedf8 = v2957;

    // 0x141e61088: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = t431;
    *(uint8_t*)0x7fff001fedae = t432;
    *(uint8_t*)0x7fff001fedad = t433;
    *(uint8_t*)0x7fff001fedac = t434;
    *(uint8_t*)0x7fff001fedab = t435;
    *(uint8_t*)0x7fff001fedaa = t436;
    *(uint8_t*)0x7fff001feda9 = t437;
    *(uint64_t*)0x7fff001feda8 = v2970;

    // 0x141e61096: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x1;
    *(uint8_t*)0x7fff001fedd3 = 0x40;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x3d;
    *(uint64_t*)0x7fff001fedd0 = v2983;

    // 0x141e610a1: mov qword ptr [rbp - 0x120], rax
    *(uint8_t*)0x7fff001fed17 = t438;
    *(uint8_t*)0x7fff001fed16 = t439;
    *(uint8_t*)0x7fff001fed15 = t440;
    *(uint8_t*)0x7fff001fed14 = t441;
    *(uint8_t*)0x7fff001fed13 = t442;
    *(uint8_t*)0x7fff001fed12 = t443;
    *(uint8_t*)0x7fff001fed11 = t444;
    *(uint64_t*)0x7fff001fed10 = v2996;

    // 0x141e610af: mov qword ptr [rbp - 0x50], rax
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3009;

    // 0x141e610c1: mov qword ptr [rbp - 0x128], r11
    *(uint8_t*)0x7fff001fed0f = t445;
    *(uint8_t*)0x7fff001fed0e = t446;
    *(uint8_t*)0x7fff001fed0d = t447;
    *(uint8_t*)0x7fff001fed0c = t448;
    *(uint8_t*)0x7fff001fed0b = t449;
    *(uint8_t*)0x7fff001fed0a = t450;
    *(uint8_t*)0x7fff001fed09 = t451;
    *(uint64_t*)0x7fff001fed08 = v3024;

    // 0x141e610cf: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t452;
    *(uint8_t*)0x7fff001fed3e = t453;
    *(uint8_t*)0x7fff001fed3d = t454;
    *(uint8_t*)0x7fff001fed3c = t455;
    *(uint8_t*)0x7fff001fed3b = t456;
    *(uint8_t*)0x7fff001fed3a = t457;
    *(uint8_t*)0x7fff001fed39 = t458;
    *(uint64_t*)0x7fff001fed38 = v3037;

    // 0x141e610dd: mov qword ptr [rbp - 8], r15
    *(uint8_t*)0x7fff001fee2f = t459;
    *(uint8_t*)0x7fff001fee2e = t460;
    *(uint8_t*)0x7fff001fee2d = t461;
    *(uint8_t*)0x7fff001fee2c = t462;
    *(uint8_t*)0x7fff001fee2b = t463;
    *(uint8_t*)0x7fff001fee2a = t464;
    *(uint8_t*)0x7fff001fee29 = t465;
    *(uint64_t*)0x7fff001fee28 = v3050;

    // 0x141e610e8: mov qword ptr [rbp - 0x90], r15
    *(uint8_t*)0x7fff001feda7 = t466;
    *(uint8_t*)0x7fff001feda6 = t467;
    *(uint8_t*)0x7fff001feda5 = t468;
    *(uint8_t*)0x7fff001feda4 = t469;
    *(uint8_t*)0x7fff001feda3 = t470;
    *(uint8_t*)0x7fff001feda2 = t471;
    *(uint8_t*)0x7fff001feda1 = t472;
    *(uint64_t*)0x7fff001feda0 = v3063;

    // 0x141e610f6: mov qword ptr [rbp - 0x130], r15
    *(uint8_t*)0x7fff001fed07 = 0xbc;
    *(uint8_t*)0x7fff001fed06 = 0x13;
    *(uint8_t*)0x7fff001fed05 = 0x9b;
    *(uint8_t*)0x7fff001fed04 = 0xa3;
    *(uint8_t*)0x7fff001fed03 = 0x8b;
    *(uint8_t*)0x7fff001fed02 = 0xe5;
    *(uint8_t*)0x7fff001fed01 = 0x8d;
    *(uint64_t*)0x7fff001fed00 = v3076;

    // 0x141e61107: mov qword ptr [r10 + r8], r11
    *(uint8_t*)0x7fff001fecff = t445;
    *(uint8_t*)0x7fff001fecfe = t446;
    *(uint8_t*)0x7fff001fecfd = t447;
    *(uint8_t*)0x7fff001fecfc = t448;
    *(uint8_t*)0x7fff001fecfb = t449;
    *(uint8_t*)0x7fff001fecfa = t450;
    *(uint8_t*)0x7fff001fecf9 = t451;
    *(uint64_t*)0x7fff001fecf8 = v3024;

    // 0x141e6113f: mov qword ptr [r10 + r8], rcx
    *(uint8_t*)0x7fff001fecff = t424;
    *(uint8_t*)0x7fff001fecfe = t425;
    *(uint8_t*)0x7fff001fecfd = t426;
    *(uint8_t*)0x7fff001fecfc = t427;
    *(uint8_t*)0x7fff001fecfb = t428;
    *(uint8_t*)0x7fff001fecfa = t429;
    *(uint8_t*)0x7fff001fecf9 = t430;
    *(uint64_t*)0x7fff001fecf8 = v2957;

    // 0x141e61177: mov qword ptr [r10 + r8], r9
    *(uint8_t*)0x7fff001fecff = t473;
    *(uint8_t*)0x7fff001fecfe = t474;
    *(uint8_t*)0x7fff001fecfd = t475;
    *(uint8_t*)0x7fff001fecfc = t476;
    *(uint8_t*)0x7fff001fecfb = t477;
    *(uint8_t*)0x7fff001fecfa = t478;
    *(uint8_t*)0x7fff001fecf9 = t479;
    *(uint64_t*)0x7fff001fecf8 = v3022;

    // 0x141e611af: mov qword ptr [r9 + r8], rdi
    *(uint64_t*)0x7fff001fecf8 = v2924;

    // 0x141e611e7: mov qword ptr [r8 + rdi], rdx
    *(uint8_t*)0x7fff001fecff = t431;
    *(uint8_t*)0x7fff001fecfe = t432;
    *(uint8_t*)0x7fff001fecfd = t433;
    *(uint8_t*)0x7fff001fecfc = t434;
    *(uint8_t*)0x7fff001fecfb = t435;
    *(uint8_t*)0x7fff001fecfa = t436;
    *(uint8_t*)0x7fff001fecf9 = t437;
    *(uint64_t*)0x7fff001fecf8 = v2970;

    // 0x141e61223: mov qword ptr [r8 + rdi], rcx
    *(uint8_t*)0x7fff001fecff = t480;
    *(uint8_t*)0x7fff001fecfe = t481;
    *(uint8_t*)0x7fff001fecfd = t482;
    *(uint8_t*)0x7fff001fecfc = t483;
    *(uint8_t*)0x7fff001fecfb = t484;
    *(uint8_t*)0x7fff001fecfa = t485;
    *(uint8_t*)0x7fff001fecf9 = t486;
    *(uint64_t*)0x7fff001fecf8 = v3401;

    // 0x141e6125b: mov qword ptr [r8 + rdi], rax
    *(uint8_t*)0x7fff001fecff = t452;
    *(uint8_t*)0x7fff001fecfe = t453;
    *(uint8_t*)0x7fff001fecfd = t454;
    *(uint8_t*)0x7fff001fecfc = t455;
    *(uint8_t*)0x7fff001fecfb = t456;
    *(uint8_t*)0x7fff001fecfa = t457;
    *(uint8_t*)0x7fff001fecf9 = t458;
    *(uint64_t*)0x7fff001fecf8 = v3037;

    // 0x141e61293: mov qword ptr [rbp - 0x118], rdx
    *(uint8_t*)0x7fff001fed1f = 0xe;
    *(uint8_t*)0x7fff001fed1e = 0x32;
    *(uint8_t*)0x7fff001fed1d = 0xd7;
    *(uint8_t*)0x7fff001fed1c = 0xd4;
    *(uint8_t*)0x7fff001fed1b = 0x31;
    *(uint8_t*)0x7fff001fed1a = 0x3d;
    *(uint8_t*)0x7fff001fed19 = 0x12;
    *(uint64_t*)0x7fff001fed18 = v3506;

    // 0x141e6129d: mov qword ptr [rbp - 0x108], r9
    *(uint8_t*)0x7fff001fed2f = 0x57;
    *(uint8_t*)0x7fff001fed2e = 0xd;
    *(uint8_t*)0x7fff001fed2d = 0x7c;
    *(uint8_t*)0x7fff001fed2c = 0x5c;
    *(uint8_t*)0x7fff001fed2b = 0x19;
    *(uint8_t*)0x7fff001fed2a = 0xd;
    *(uint8_t*)0x7fff001fed29 = 0xc5;
    *(uint64_t*)0x7fff001fed28 = v3525;

    // 0x141e612a7: mov qword ptr [rbp - 0x100], rbx
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v2844;

    // 0x141e612c6: mov qword ptr [rbp - 0x98], rdx
    *(uint8_t*)0x7fff001fed9f = 0xf1;
    *(uint8_t*)0x7fff001fed9e = 0xcd;
    *(uint8_t*)0x7fff001fed9d = 0xa8;
    *(uint8_t*)0x7fff001fed9c = 0x2a;
    *(uint8_t*)0x7fff001fed9b = 0xce;
    *(uint8_t*)0x7fff001fed9a = 0xe2;
    *(uint8_t*)0x7fff001fed99 = 0xdd;
    *(uint64_t*)0x7fff001fed98 = v3567;

    // 0x141e612cd: mov qword ptr [rdi + rdx], r8
    *(uint64_t*)0x7fff001fecf8 = v3487;

    // 0x141e61321: cmp r12, r8
    *(bytes<0>*)<sym> = 0x1a2f4079989ba65e;

    // 0x141e61342: mov qword ptr [rbp - 0x10], rax
    *(uint64_t*)0x7fff001fee20 = v3686;

    // 0x141e61351: mov qword ptr [rbp - 8], r11
    *(uint8_t*)0x7fff001fee2f = t487;
    *(uint8_t*)0x7fff001fee2e = t488;
    *(uint8_t*)0x7fff001fee2d = t489;
    *(uint8_t*)0x7fff001fee2c = t490;
    *(uint8_t*)0x7fff001fee2b = t491;
    *(uint8_t*)0x7fff001fee2a = t492;
    *(uint8_t*)0x7fff001fee29 = t493;
    *(uint64_t*)0x7fff001fee28 = v3742;

    // 0x141e6137f: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v3802;

    // 0x141e613aa: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v3860;

    // 0x141e613d8: mov qword ptr [rbp - 0x20], rdx
    *(uint64_t*)0x7fff001fee10 = v3642;

    // 0x141e61410: cmp r12, rdi
    *(bytes<0>*)<sym> = 0xcb429f7ff8589874;

    // 0x141e61416: mov qword ptr [rbp - 0x18], rcx
    *(uint64_t*)0x7fff001fee18 = v3986;

    // 0x141e6143a: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xac;
    *(uint8_t*)0x7fff001fed46 = 0x1b;
    *(uint8_t*)0x7fff001fed45 = 0xb5;
    *(uint8_t*)0x7fff001fed44 = 0xf1;
    *(uint8_t*)0x7fff001fed43 = 0x4a;
    *(uint8_t*)0x7fff001fed42 = 0xc6;
    *(uint8_t*)0x7fff001fed41 = 0xe1;
    *(uint64_t*)0x7fff001fed40 = v4045;

    // 0x141e6144b: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x77;
    *(uint8_t*)0x7fff001fed8e = 0x23;
    *(uint8_t*)0x7fff001fed8d = 0x72;
    *(uint8_t*)0x7fff001fed8c = 0xf6;
    *(uint8_t*)0x7fff001fed8b = 0x3b;
    *(uint8_t*)0x7fff001fed8a = 0xa5;
    *(uint8_t*)0x7fff001fed89 = 0x66;
    *(uint64_t*)0x7fff001fed88 = v2848;

    // 0x141e614fc: cmp ebx, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e61513: mov qword ptr [rsi + r9], rdx
    *(uint8_t*)0x7fff001fecff = 0xf1;
    *(uint8_t*)0x7fff001fecfe = 0xcd;
    *(uint8_t*)0x7fff001fecfd = 0xa8;
    *(uint8_t*)0x7fff001fecfc = 0x2a;
    *(uint64_t*)0x7fff001fecf8 = v4270;

    // 0x141e61517: cmp eax, r13d
    *(bytes<0>*)<sym> = 0xafcd1d;

    // 0x141e6153a: mov qword ptr [rbp - 0x40], r12
    *(uint64_t*)0x7fff001fedf0 = v4143;

    // 0x141e61559: mov dword ptr [rbp - 0x64], eax
    *(uint8_t*)0x7fff001fedcf = 0x3b;
    *(uint8_t*)0x7fff001fedce = 0xa4;
    *(uint8_t*)0x7fff001fedcd = 0xff;
    *(uint8_t*)0x7fff001fedcc = 0xff;
    *(uint32_t*)0x7fff001fedcc = 0x3ba4ffff;

    // 0x141e6156f: test r8d, 0xffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e61580: cmp r9d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x141e61591: cmp r15d, edi
    *(bytes<0>*)<sym> = 0x689b3e;

    // 0x141e615b6: mov qword ptr [rbp - 0xe8], rdx
    *(uint8_t*)0x7fff001fed4f = 0xaf;
    *(uint8_t*)0x7fff001fed4e = 0x80;
    *(uint8_t*)0x7fff001fed4d = 0x68;
    *(uint8_t*)0x7fff001fed4c = 0x9b;
    *(uint8_t*)0x7fff001fed4b = 0x3e;
    *(uint8_t*)0x7fff001fed4a = 0xaf;
    *(uint8_t*)0x7fff001fed49 = 0xcd;
    *(uint64_t*)0x7fff001fed48 = v4523;

    // 0x141e615ef: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0xaf;
    *(uint8_t*)0x7fff001fed5e = 0x80;
    *(uint8_t*)0x7fff001fed5d = 0x68;
    *(uint8_t*)0x7fff001fed5c = 0x9b;
    *(uint8_t*)0x7fff001fed5b = 0x3e;
    *(uint8_t*)0x7fff001fed5a = 0xaf;
    *(uint8_t*)0x7fff001fed59 = 0xcd;
    *(uint64_t*)0x7fff001fed58 = v4593;

    // 0x141e61720: mov dword ptr [rcx + r10], edx
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint32_t*)0x7fff001fecf8 = 0x0;

    // 0x141e61738: cmp r8, rax
    *(bytes<0>*)<sym> = t494;

    // 0x141e61755: and eax, edi
    *(bytes<0>*)<sym> = t495;

    // 0x141e6175a: mov qword ptr [rbp - 0x80], rax
    *(uint8_t*)0x7fff001fedb7 = t496;
    *(uint8_t*)0x7fff001fedb6 = t497;
    *(uint8_t*)0x7fff001fedb5 = t498;
    *(uint8_t*)0x7fff001fedb4 = t499;
    *(uint8_t*)0x7fff001fedb3 = t500;
    *(uint8_t*)0x7fff001fedb2 = t501;
    *(uint8_t*)0x7fff001fedb1 = t502;
    *(uint64_t*)0x7fff001fedb0 = v4977;

    // 0x141e617f1: mov qword ptr [rbp - 0xc0], rcx
    *(uint8_t*)0x7fff001fed77 = 0x69;
    *(uint8_t*)0x7fff001fed76 = 0x36;
    *(uint8_t*)0x7fff001fed75 = 0x69;
    *(uint8_t*)0x7fff001fed74 = 0x14;
    *(uint8_t*)0x7fff001fed73 = 0x93;
    *(uint8_t*)0x7fff001fed72 = 0xaa;
    *(uint8_t*)0x7fff001fed71 = 0xb4;
    *(uint64_t*)0x7fff001fed70 = v5150;

    // 0x141e6180f: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x90;
    *(uint8_t*)0x7fff001fed6e = 0xea;
    *(uint8_t*)0x7fff001fed6d = 0x51;
    *(uint8_t*)0x7fff001fed6c = 0x31;
    *(uint8_t*)0x7fff001fed6b = 0x99;
    *(uint8_t*)0x7fff001fed6a = 0x11;
    *(uint8_t*)0x7fff001fed69 = 0x72;
    *(uint64_t*)0x7fff001fed68 = v5190;

    // 0x141e61827: mov qword ptr [rbp - 0x28], rcx
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5218;

    // 0x141e61855: mov qword ptr [rbp - 8], rdx
    *(uint64_t*)0x7fff001fee28 = v5001;

    // 0x141e6188e: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = 0x9f;
    *(uint8_t*)0x7fff001fed7e = 0x24;
    *(uint8_t*)0x7fff001fed7d = 0x90;
    *(uint8_t*)0x7fff001fed7c = 0x7b;
    *(uint8_t*)0x7fff001fed7b = 0x3d;
    *(uint8_t*)0x7fff001fed7a = 0x3f;
    *(uint8_t*)0x7fff001fed79 = 0x6a;
    *(uint64_t*)0x7fff001fed78 = v5343;

    // 0x141e618a6: mov qword ptr [rbp - 0x78], rdx
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v5367;

    // 0x141e619f9: mov qword ptr [rbp - 0x70], rdi
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5767;

    // 0x141e61a32: and r9d, r10d
    *(bytes<0>*)<sym> = t503;

    // 0x141e61a38: mov qword ptr [rbp - 0x20], r9
    *(uint8_t*)0x7fff001fee17 = t504;
    *(uint8_t*)0x7fff001fee16 = t505;
    *(uint8_t*)0x7fff001fee15 = t506;
    *(uint8_t*)0x7fff001fee14 = t507;
    *(uint8_t*)0x7fff001fee13 = t508;
    *(uint8_t*)0x7fff001fee12 = t509;
    *(uint8_t*)0x7fff001fee11 = t510;
    *(uint64_t*)0x7fff001fee10 = v5843;

    // 0x141e61a46: mov qword ptr [rbp - 0xd0], r8
    *(uint8_t*)0x7fff001fed67 = t511;
    *(uint8_t*)0x7fff001fed66 = t512;
    *(uint8_t*)0x7fff001fed65 = t513;
    *(uint8_t*)0x7fff001fed64 = t514;
    *(uint8_t*)0x7fff001fed63 = t515;
    *(uint8_t*)0x7fff001fed62 = t516;
    *(uint8_t*)0x7fff001fed61 = t517;
    *(uint64_t*)0x7fff001fed60 = v5874;

    // 0x141e61b76: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v6220;

    // 0x141e61bb3: mov qword ptr [rbp - 0x18], r14
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6295;

    // 0x141e61bf8: mov qword ptr [rbp - 0xb0], r11
    *(uint8_t*)0x7fff001fed87 = t518;
    *(uint8_t*)0x7fff001fed86 = t519;
    *(uint8_t*)0x7fff001fed85 = t520;
    *(uint8_t*)0x7fff001fed84 = t521;
    *(uint8_t*)0x7fff001fed83 = t522;
    *(uint8_t*)0x7fff001fed82 = t523;
    *(uint8_t*)0x7fff001fed81 = t524;
    *(uint64_t*)0x7fff001fed80 = v6403;

    // 0x141e61c0c: mov ecx, r14d
    *(bytes<0>*)<sym> = t525;

    // 0x141e61c0f: and ecx, r10d
    *(bytes<0>*)<sym> = t526;

    // 0x141e61c17: mov eax, r14d
    *(bytes<0>*)<sym> = t525;

    // 0x141e61c1a: and eax, esi
    *(bytes<0>*)<sym> = t527;

    // 0x141e61c1c: add eax, eax
    *(bytes<0>*)<sym> = t528;

    // 0x141e61c1e: add esi, r14d
    *(bytes<0>*)<sym> = t529;

    // 0x141e61c21: and esi, r10d
    *(bytes<0>*)<sym> = t530;

    // 0x141e61c24: neg eax
    *(bytes<0>*)<sym> = t531;

    // 0x141e61c26: lea ebx, [r14 + rax]
    *(bytes<0>*)<sym> = t532;

    // 0x141e61c2a: add ebx, 0x179d4
    *(bytes<0>*)<sym> = t533;

    // 0x141e61c30: and ebx, r10d
    *(bytes<0>*)<sym> = t534;

    // 0x141e61c3a: mov r9d, edx
    *(bytes<0>*)<sym> = t535;

    // 0x141e61c3d: and r9d, r10d
    *(bytes<0>*)<sym> = t536;

    // 0x141e61c47: and eax, 0x139450
    *(bytes<0>*)<sym> = t537;

    // 0x141e61c4f: cmp ebx, esi
    *(bytes<0>*)<sym> = t538;

    // 0x141e61c55: cmp esi, ecx
    *(bytes<0>*)<sym> = t539;

    // 0x141e61c57: adc edx, 0x9ca28
    *(bytes<0>*)<sym> = t540;

    // 0x141e61c5f: sub ecx, eax
    *(bytes<0>*)<sym> = t541;

    // 0x141e61c61: sub ecx, r8d
    *(bytes<0>*)<sym> = t542;

    // 0x141e61c6e: and r11d, r10d
    *(bytes<0>*)<sym> = t543;

    // 0x141e61c78: mov r13d, r15d
    *(bytes<0>*)<sym> = t544;

    // 0x141e61c7b: and r13d, r10d
    *(bytes<0>*)<sym> = t545;

    // 0x141e61c85: and esi, 0x19305e
    *(bytes<0>*)<sym> = t546;

    // 0x141e61c8b: and edx, r10d
    *(bytes<0>*)<sym> = t547;

    // 0x141e61c90: cmp r11d, edx
    *(bytes<0>*)<sym> = t548;

    // 0x141e61c97: or eax, r8d
    *(bytes<0>*)<sym> = t549;

    // 0x141e61c9a: neg eax
    *(bytes<0>*)<sym> = t550;

    // 0x141e61c9e: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t551;

    // 0x141e61ca6: mov eax, ecx
    *(bytes<0>*)<sym> = t552;

    // 0x141e61ca8: and eax, r8d
    *(bytes<0>*)<sym> = t553;

    // 0x141e61cab: or eax, edi
    *(bytes<0>*)<sym> = t554;

    // 0x141e61cad: cmp edx, r9d
    *(bytes<0>*)<sym> = t555;

    // 0x141e61cb0: adc r15d, 0x1c982f
    *(bytes<0>*)<sym> = t556;

    // 0x141e61cc7: sub r11d, esi
    *(bytes<0>*)<sym> = t557;

    // 0x141e61cca: sub r11d, eax
    *(bytes<0>*)<sym> = t558;

    // 0x141e61ce5: xor ebx, r11d
    *(bytes<0>*)<sym> = t559;

    // 0x141e61ce8: and r9d, r10d
    *(bytes<0>*)<sym> = t560;

    // 0x141e61ceb: and r15d, r10d
    *(bytes<0>*)<sym> = t561;

    // 0x141e61cf8: cmp r13d, r15d
    *(bytes<0>*)<sym> = t562;

    // 0x141e61d08: or eax, esi
    *(bytes<0>*)<sym> = t563;

    // 0x141e61d0a: neg eax
    *(bytes<0>*)<sym> = t564;

    // 0x141e61d0c: test eax, 0x1fffff
    *(bytes<0>*)<sym> = t565;

    // 0x141e61d17: cmp r9d, r15d
    *(bytes<0>*)<sym> = t566;

    // 0x141e61d24: movzx eax, cl
    *(bytes<0>*)<sym> = t567;
    *(bytes<0>*)<sym> = t568;

    // 0x141e61d6a: mov qword ptr [rbp - 0x40], r8
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7024;

    // 0x141e61dff: mov qword ptr [rbp - 0x48], rdx
    *(uint8_t*)0x7fff001fedef = 0xf1;
    *(uint8_t*)0x7fff001fedee = 0xcd;
    *(uint8_t*)0x7fff001feded = 0xa8;
    *(uint8_t*)0x7fff001fedec = 0x2a;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v7220;

    // 0x141e61e14: mov qword ptr [rbp - 0x30], rdx
    *(uint8_t*)0x7fff001fee07 = t569;
    *(uint8_t*)0x7fff001fee06 = t570;
    *(uint8_t*)0x7fff001fee05 = t571;
    *(uint8_t*)0x7fff001fee04 = t572;
    *(uint8_t*)0x7fff001fee03 = t573;
    *(uint8_t*)0x7fff001fee02 = t574;
    *(uint8_t*)0x7fff001fee01 = t575;
    *(uint64_t*)0x7fff001fee00 = v7258;

    // 0x141e61e22: mov qword ptr [rbp - 0x58], rax
    *(uint8_t*)0x7fff001feddf = t576;
    *(uint8_t*)0x7fff001fedde = t577;
    *(uint8_t*)0x7fff001feddd = t578;
    *(uint8_t*)0x7fff001feddc = t579;
    *(uint8_t*)0x7fff001feddb = t580;
    *(uint8_t*)0x7fff001fedda = t581;
    *(uint8_t*)0x7fff001fedd9 = t582;
    *(uint64_t*)0x7fff001fedd8 = v7282;

    // 0x141e61e4c: or eax, r14d
    *(bytes<0>*)<sym> = t583;

    // 0x141e61e4f: lea edx, [r12 + r14]
    *(bytes<0>*)<sym> = t584;

    // 0x141e61e58: sub edx, eax
    *(bytes<0>*)<sym> = t585;

    // 0x141e61e60: mov r8d, r14d
    *(bytes<0>*)<sym> = t583;

    // 0x141e61e63: and r8d, r13d
    *(bytes<0>*)<sym> = t586;

    // 0x141e61e66: and ecx, r13d
    *(bytes<0>*)<sym> = t587;

    // 0x141e61e69: and edx, r13d
    *(bytes<0>*)<sym> = t588;

    // 0x141e61e7a: mov r12d, r10d
    *(bytes<0>*)<sym> = t589;

    // 0x141e61e7d: and r12d, r13d
    *(bytes<0>*)<sym> = t590;

    // 0x141e61e80: lea eax, [r9 + r10]
    *(bytes<0>*)<sym> = t591;

    // 0x141e61e84: or r10d, r9d
    *(bytes<0>*)<sym> = t592;

    // 0x141e61e89: cmp r8d, ecx
    *(bytes<0>*)<sym> = t593;

    // 0x141e61e92: cmp edx, ecx
    *(bytes<0>*)<sym> = t594;

    // 0x141e61e98: add eax, ebx
    *(bytes<0>*)<sym> = t595;

    // 0x141e61e9c: and ecx, r13d
    *(bytes<0>*)<sym> = t596;

    // 0x141e61e9f: sub eax, r10d
    *(bytes<0>*)<sym> = t597;

    // 0x141e61ea2: sub eax, r8d
    *(bytes<0>*)<sym> = t598;

    // 0x141e61ea5: and r13d, eax
    *(bytes<0>*)<sym> = t599;

    // 0x141e61eb3: mov qword ptr [rbp - 0x38], r14
    *(uint8_t*)0x7fff001fedff = t600;
    *(uint8_t*)0x7fff001fedfe = t601;
    *(uint8_t*)0x7fff001fedfd = t602;
    *(uint8_t*)0x7fff001fedfc = t603;
    *(uint8_t*)0x7fff001fedfb = t604;
    *(uint8_t*)0x7fff001fedfa = t605;
    *(uint8_t*)0x7fff001fedf9 = t606;
    *(uint64_t*)0x7fff001fedf8 = v7538;

    // 0x141e61ebb: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = 0x0;
    *(uint8_t*)0x7fff001fee2e = 0x0;
    *(uint8_t*)0x7fff001fee2d = 0x0;
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v7556;

    // 0x141e61ec4: cmp r12d, ecx
    *(bytes<0>*)<sym> = t607;

    // 0x141e61ee3: mov qword ptr [rsi + r15], r14
    *(uint8_t*)0x7fff001ff00f = 0xaf;
    *(uint8_t*)0x7fff001ff00e = 0x80;
    *(uint8_t*)0x7fff001ff00d = 0x68;
    *(uint8_t*)0x7fff001ff00c = 0x9b;
    *(uint8_t*)0x7fff001ff00b = 0x3e;
    *(uint8_t*)0x7fff001ff00a = 0xaf;
    *(uint8_t*)0x7fff001ff009 = 0xcd;
    *(uint64_t*)0x7fff001ff008 = v7597;

    // 0x141e61ee7: add r9d, ebx
    *(bytes<0>*)<sym> = t608;

    // 0x141e61eea: test r9d, 0x7fffffff
    *(bytes<0>*)<sym> = t609;

    // 0x141e61efb: cmp r13d, ecx
    *(bytes<0>*)<sym> = t610;

    // 0x141e61f0c: mov qword ptr [r12], r14
    *(uint8_t*)0x7fff001fee47 = t611;
    *(uint8_t*)0x7fff001fee46 = t612;
    *(uint8_t*)0x7fff001fee45 = t613;
    *(uint8_t*)0x7fff001fee44 = t614;
    *(uint8_t*)0x7fff001fee43 = t615;
    *(uint8_t*)0x7fff001fee42 = t616;
    *(uint8_t*)0x7fff001fee41 = t617;
    *(uint64_t*)0x7fff001fee40 = v7652;

    // 0x141e61f10: mov qword ptr [r12 + 8], r11
    *(uint8_t*)0x7fff001fee4f = t618;
    *(uint8_t*)0x7fff001fee4e = t619;
    *(uint8_t*)0x7fff001fee4d = t620;
    *(uint8_t*)0x7fff001fee4c = t621;
    *(uint8_t*)0x7fff001fee4b = t622;
    *(uint8_t*)0x7fff001fee4a = t623;
    *(uint8_t*)0x7fff001fee49 = t624;
    *(uint64_t*)0x7fff001fee48 = v7162;

    // 0x141e61f19: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t625;
    *(uint8_t*)0x7fff001fee76 = t626;
    *(uint8_t*)0x7fff001fee75 = t627;
    *(uint8_t*)0x7fff001fee74 = t628;
    *(uint8_t*)0x7fff001fee73 = t629;
    *(uint8_t*)0x7fff001fee72 = t630;
    *(uint8_t*)0x7fff001fee71 = t631;
    *(uint64_t*)0x7fff001fee70 = v7676;

    // 0x141e61f21: mov qword ptr [r12 + 0x88], rdi
    *(uint8_t*)0x7fff001feecf = t632;
    *(uint8_t*)0x7fff001feece = t633;
    *(uint8_t*)0x7fff001feecd = t634;
    *(uint8_t*)0x7fff001feecc = t635;
    *(uint8_t*)0x7fff001feecb = t636;
    *(uint8_t*)0x7fff001feeca = t637;
    *(uint8_t*)0x7fff001feec9 = t638;
    *(uint64_t*)0x7fff001feec8 = v7338;

    // 0x141e61f29: add r10d, r8d
    *(bytes<0>*)<sym> = t639;

    // 0x141e61f2c: neg r10d
    *(bytes<0>*)<sym> = t640;

    // 0x141e61f2f: test r10d, 0x7fffffff
    *(bytes<0>*)<sym> = t641;

    // 0x141e61f5e: movzx ecx, dil
    *(bytes<0>*)<sym> = t642;
    *(bytes<0>*)<sym> = t643;

    // 0x141e61f7e: mov qword ptr [r12 + 0xe8], rcx
    *(uint8_t*)0x7fff001fef2f = t644;
    *(uint8_t*)0x7fff001fef2e = t645;
    *(uint8_t*)0x7fff001fef2d = t646;
    *(uint8_t*)0x7fff001fef2c = t647;
    *(uint8_t*)0x7fff001fef2b = t648;
    *(uint8_t*)0x7fff001fef2a = t649;
    *(uint8_t*)0x7fff001fef29 = t650;
    *(uint64_t*)0x7fff001fef28 = v7820;

    // 0x141e6205b: mov qword ptr [r12 + 0xf0], r15
    *(uint8_t*)0x7fff001fef37 = t651;
    *(uint8_t*)0x7fff001fef36 = t652;
    *(uint8_t*)0x7fff001fef35 = t653;
    *(uint8_t*)0x7fff001fef34 = t654;
    *(uint8_t*)0x7fff001fef33 = t655;
    *(uint8_t*)0x7fff001fef32 = t656;
    *(uint8_t*)0x7fff001fef31 = t657;
    *(uint64_t*)0x7fff001fef30 = v8050;

    // 0x141e6207b: mov qword ptr [r12 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t658;
    *(uint8_t*)0x7fff001fef46 = t659;
    *(uint8_t*)0x7fff001fef45 = t660;
    *(uint8_t*)0x7fff001fef44 = t661;
    *(uint8_t*)0x7fff001fef43 = t662;
    *(uint8_t*)0x7fff001fef42 = t663;
    *(uint8_t*)0x7fff001fef41 = t664;
    *(uint64_t*)0x7fff001fef40 = v8085;

    // 0x141e62098: mov qword ptr [r12 + 0x170], rcx
    *(uint8_t*)0x7fff001fefb7 = t665;
    *(uint8_t*)0x7fff001fefb6 = t666;
    *(uint8_t*)0x7fff001fefb5 = t667;
    *(uint8_t*)0x7fff001fefb4 = t668;
    *(uint8_t*)0x7fff001fefb3 = t669;
    *(uint8_t*)0x7fff001fefb2 = t670;
    *(uint8_t*)0x7fff001fefb1 = t671;
    *(uint64_t*)0x7fff001fefb0 = v8120;

    // 0x141e620aa: mov qword ptr [r12 + 0x198], rcx
    *(uint8_t*)0x7fff001fefdf = 0x4f;
    *(uint8_t*)0x7fff001fefde = 0xe0;
    *(uint8_t*)0x7fff001fefdd = 0x11;
    *(uint8_t*)0x7fff001fefdc = 0x37;
    *(uint8_t*)0x7fff001fefdb = 0x85;
    *(uint8_t*)0x7fff001fefda = 0xcb;
    *(uint8_t*)0x7fff001fefd9 = 0x71;
    *(uint64_t*)0x7fff001fefd8 = v8139;

    // 0x141e620ca: mov qword ptr [r12 + 0x1a0], rcx
    *(uint8_t*)0x7fff001fefe7 = t672;
    *(uint8_t*)0x7fff001fefe6 = t673;
    *(uint8_t*)0x7fff001fefe5 = t674;
    *(uint8_t*)0x7fff001fefe4 = t675;
    *(uint8_t*)0x7fff001fefe3 = t676;
    *(uint8_t*)0x7fff001fefe2 = t677;
    *(uint8_t*)0x7fff001fefe1 = t678;
    *(uint64_t*)0x7fff001fefe0 = v8162;

    // 0x14047c3fe: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x47;
    *(uint8_t*)0x7fff001fee39 = 0xc4;
    *(uint64_t*)0x7fff001fee38 = 0x14047c403;

    // 0x14047c40b: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x47;
    *(uint8_t*)0x7fff001feff9 = 0xc4;
    *(uint64_t*)0x7fff001feff8 = 0x14047c40f;

    // 0xaf80689b3eafcd1d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t679;
    *(uint8_t*)0xaf80689b3eafcd1d = t679;

    // 0xaf80689b3eafcd1f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t680;
    *(uint8_t*)0xaf80689b3eafcd1d = t680;

    // 0xaf80689b3eafcd21: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t681;
    *(uint8_t*)0xaf80689b3eafcd1d = t681;

    // 0xaf80689b3eafcd23: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t682;
    *(uint8_t*)0xaf80689b3eafcd1d = t682;

    // 0xaf80689b3eafcd25: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t683;
    *(uint8_t*)0xaf80689b3eafcd1d = t683;

    // 0xaf80689b3eafcd27: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t684;
    *(uint8_t*)0xaf80689b3eafcd1d = t684;

    // 0xaf80689b3eafcd29: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t685;
    *(uint8_t*)0xaf80689b3eafcd1d = t685;

    // 0xaf80689b3eafcd2b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t686;
    *(uint8_t*)0xaf80689b3eafcd1d = t686;

    // 0xaf80689b3eafcd2d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t687;
    *(uint8_t*)0xaf80689b3eafcd1d = t687;

    // 0xaf80689b3eafcd2f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t688;
    *(uint8_t*)0xaf80689b3eafcd1d = t688;

    // 0xaf80689b3eafcd31: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t689;
    *(uint8_t*)0xaf80689b3eafcd1d = t689;

    // 0xaf80689b3eafcd33: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t690;
    *(uint8_t*)0xaf80689b3eafcd1d = t690;

    // 0xaf80689b3eafcd35: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t691;
    *(uint8_t*)0xaf80689b3eafcd1d = t691;

    // 0xaf80689b3eafcd37: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t692;
    *(uint8_t*)0xaf80689b3eafcd1d = t692;

    // 0xaf80689b3eafcd39: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t693;
    *(uint8_t*)0xaf80689b3eafcd1d = t693;

    // 0xaf80689b3eafcd3b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t694;
    *(uint8_t*)0xaf80689b3eafcd1d = t694;

    // 0xaf80689b3eafcd3d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t695;
    *(uint8_t*)0xaf80689b3eafcd1d = t695;

    // 0xaf80689b3eafcd3f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t696;
    *(uint8_t*)0xaf80689b3eafcd1d = t696;

    // 0xaf80689b3eafcd41: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t697;
    *(uint8_t*)0xaf80689b3eafcd1d = t697;

    // 0xaf80689b3eafcd43: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t698;
    *(uint8_t*)0xaf80689b3eafcd1d = t698;

    // 0xaf80689b3eafcd45: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t699;
    *(uint8_t*)0xaf80689b3eafcd1d = t699;

    // 0xaf80689b3eafcd47: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t700;
    *(uint8_t*)0xaf80689b3eafcd1d = t700;

    // 0xaf80689b3eafcd49: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t701;
    *(uint8_t*)0xaf80689b3eafcd1d = t701;

    // 0xaf80689b3eafcd4b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t702;
    *(uint8_t*)0xaf80689b3eafcd1d = t702;

    // 0xaf80689b3eafcd4d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t703;
    *(uint8_t*)0xaf80689b3eafcd1d = t703;

    // 0xaf80689b3eafcd4f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t704;
    *(uint8_t*)0xaf80689b3eafcd1d = t704;

    // 0xaf80689b3eafcd51: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t705;
    *(uint8_t*)0xaf80689b3eafcd1d = t705;

    // 0xaf80689b3eafcd53: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t706;
    *(uint8_t*)0xaf80689b3eafcd1d = t706;

    // 0xaf80689b3eafcd55: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t707;
    *(uint8_t*)0xaf80689b3eafcd1d = t707;

    // 0xaf80689b3eafcd57: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t708;
    *(uint8_t*)0xaf80689b3eafcd1d = t708;

    // 0xaf80689b3eafcd59: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t709;
    *(uint8_t*)0xaf80689b3eafcd1d = t709;

    // 0xaf80689b3eafcd5b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t710;
    *(uint8_t*)0xaf80689b3eafcd1d = t710;

    // 0xaf80689b3eafcd5d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t711;
    *(uint8_t*)0xaf80689b3eafcd1d = t711;

    // 0xaf80689b3eafcd5f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t712;
    *(uint8_t*)0xaf80689b3eafcd1d = t712;

    // 0xaf80689b3eafcd61: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t713;
    *(uint8_t*)0xaf80689b3eafcd1d = t713;

    // 0xaf80689b3eafcd63: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t714;
    *(uint8_t*)0xaf80689b3eafcd1d = t714;

    // 0xaf80689b3eafcd65: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t715;
    *(uint8_t*)0xaf80689b3eafcd1d = t715;

    // 0xaf80689b3eafcd67: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t716;
    *(uint8_t*)0xaf80689b3eafcd1d = t716;

    // 0xaf80689b3eafcd69: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t717;
    *(uint8_t*)0xaf80689b3eafcd1d = t717;

    // 0xaf80689b3eafcd6b: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t718;
    *(uint8_t*)0xaf80689b3eafcd1d = t718;

    // 0xaf80689b3eafcd6d: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t719;
    *(uint8_t*)0xaf80689b3eafcd1d = t719;

    // 0xaf80689b3eafcd6f: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t720;
    *(uint8_t*)0xaf80689b3eafcd1d = t720;

    // 0xaf80689b3eafcd71: add byte ptr [rax], al
    *(uint8_t*)0xaf80689b3eafcd1d = t721;
    *(uint8_t*)0xaf80689b3eafcd1d = t721;
```
