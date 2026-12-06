# Devirtualized pseudocode — chain driver_1403af0ea

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403af0ea` |
| seed | `0xa90d8d53e8fccf08` |
| insns_emulated | `4000` |
| expected_insns | `1257` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x14f2` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1180 |
| raw mem_writes | 6750 |
| stmts after lifting | 7930 |
| constant-only writes before fold | 6735 |
| constant-only writes after fold  | 6735 |
| byte-stores coalesced | 139 |
| stmts killed by DCE | 6066 |
| CSE duplicate RHS avoided | 15 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 0.22 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x0
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001feff8
   rip = 0x14f4
```

## CSE common sub-expressions

```
    t1 = (v3295 + v3099)
    t2 = (v3307 - v3303)
    t3 = (v3333 - v3359)
    t4 = (v3349 + v3359)
    t5 = (v4723 ^ v4719)
    t6 = (v4725 * v4719)
    t7 = (v4736 >> 0x3c)
    t8 = (v4745 >> 0x20)
    t9 = (v4747 >> (zext<64>(extract<7:0>(v4738)) & 0x3f))
   t10 = (v4754 ^ v4732)
   t11 = (v4769 * v4719)
   t12 = (v4782 ^ v4780)
   t13 = (v4784 * v4780)
   t14 = (v4795 >> 0x3c)
   t15 = (v4804 >> 0x20)
   t16 = (v4806 >> (zext<64>(extract<7:0>(v4797)) & 0x3f))
   t17 = (v4813 ^ v4791)
   t18 = (v4820 * v4780)
   t19 = (v4827 ^ v4776)
   t20 = (v4838 ^ v4831)
   t21 = (v4849 ^ v4847)
   t22 = (v4851 * v4847)
   t23 = (v4862 >> 0x3c)
   t24 = (v4871 >> 0x20)
   t25 = (v4873 >> (zext<64>(extract<7:0>(v4864)) & 0x3f))
   t26 = (v4880 ^ v4858)
   t27 = (v4887 * v4847)
   t28 = (v4894 ^ v4776)
   t29 = (v4907 ^ v4905)
   t30 = (v4909 * v4905)
   t31 = (v4920 >> 0x3c)
   t32 = (v4929 >> 0x20)
   t33 = (v4931 >> (zext<64>(extract<7:0>(v4922)) & 0x3f))
   t34 = (v4945 ^ v4898)
   t35 = (v4947 | v4840)
   t36 = (v4938 ^ v4916)
   t37 = (v4961 * v4905)
   t38 = (v4968 ^ v4776)
   t39 = (v4979 ^ v4972)
   t40 = (v4981 | v4954)
   t41 = concat(0x0, ((v5049 == 1) ? 0x1 : 0x0))
   t42 = (v5055 ^ v5053)
   t43 = (v5057 * v5053)
   t44 = (v5068 >> 0x3c)
   t45 = (v5077 >> 0x20)
   t46 = (v5079 >> (zext<64>(extract<7:0>(v5070)) & 0x3f))
   t47 = (v5086 ^ v5064)
   t48 = (v5093 * v5053)
   t49 = (v5100 ^ v4776)
   t50 = (v5122 - v4761)
   t51 = (v5124 - v5033)
   t52 = (v5142 ^ v5140)
   t53 = (v5144 * v5140)
   t54 = (v5155 >> 0x3c)
   t55 = (v5164 >> 0x20)
   t56 = (v5166 >> (zext<64>(extract<7:0>(v5157)) & 0x3f))
   t57 = (v5180 + v5132)
   t58 = (v5173 ^ v5151)
   t59 = (v5190 * v5140)
   t60 = (v5203 ^ v5201)
   t61 = (v5205 * v5201)
   t62 = (v5216 >> 0x3c)
   t63 = (v5225 >> 0x20)
   t64 = (v5227 >> (zext<64>(extract<7:0>(v5218)) & 0x3f))
   t65 = (v5234 ^ v5212)
   t66 = (v5241 * v5201)
   t67 = zext<?>(v5252)
   t68 = (v5182 * v5253)
   t69 = (v5033 + v5271)
   t70 = (v5286 + v4761)
   t71 = (v5296 - v5288)
   t72 = (v5197 ^ v5248)
   t73 = (v5346 ^ v5344)
   t74 = (v5348 * v5344)
   t75 = (v5359 >> 0x3c)
   t76 = (v5368 >> 0x20)
   t77 = (v5370 >> (zext<64>(extract<7:0>(v5361)) & 0x3f))
   t78 = (v5377 ^ v5355)
   t79 = (v5384 * v5344)
   t80 = (v5391 ^ v5248)
   t81 = concat(0xd63ee7ffd15122, ((v5410 == 1) ? 0x1 : 0x0))
   t82 = (v5420 ^ v5418)
   t83 = (v5422 * v5418)
   t84 = (v5433 >> 0x3c)
   t85 = (v5442 >> 0x20)
   t86 = (v5444 >> (zext<64>(extract<7:0>(v5435)) & 0x3f))
   t87 = (v5451 ^ v5429)
   t88 = (v5458 * v5418)
   t89 = (v5465 ^ v5248)
   t90 = concat(0x0, ((v5484 == 1) ? 0x1 : 0x0))
   t91 = (v4721 ^ v5492)
   t92 = (v5494 * v5492)
   t93 = (v5505 >> 0x3c)
   t94 = (v5514 >> 0x20)
   t95 = (v5516 >> (zext<64>(extract<7:0>(v5507)) & 0x3f))
   t96 = (v5523 ^ v5501)
   t97 = (v5530 * v5492)
   t98 = (v5537 ^ v5248)
   t99 = (v5559 - v4761)
  t100 = (v5561 - v5033)
  t101 = (v5569 - v5271)
  t102 = (v5593 + v5585)
  t103 = (v5288 + v2792)
  t104 = (v5619 + v5611)
  t105 = zext<?>(v5629)
  t106 = concat(extract<63:8>(v5630), (((v5410 == 1) ? 0x1 : 0x0) & ((v5338 == 1) ? 0x1 : 0x0)))
  t107 = concat(extract<63:8>(v5630), ((((v5410 == 1) ? 0x1 : 0x0) & ((v5338 == 1) ? 0x1 : 0x0)) & ((v5484 == 1) ? 0x1 : 0x0)))
  t108 = zext<?>(v5647)
  t109 = (v5783 - v5820)
  t110 = (v5848 * v5253)
  t111 = (v5832 + v5850)
  t112 = zext<?>(v5866)
  t113 = zext<?>(v5869)
  t114 = zext<?>(v5879)
  t115 = zext<?>(v5882)
  t116 = zext<?>(v5890)
  t117 = zext<?>(v5899)
  t118 = zext<?>(v5908)
  t119 = zext<?>(v5916)
  t120 = zext<?>(v5925)
  t121 = zext<?>(v5928)
  t122 = zext<?>(v5937)
  t123 = (v5945 >> 0x1f)
  t124 = zext<?>(v5954)
  t125 = zext<?>(v5957)
  t126 = (v5965 >> 0x1e)
  t127 = zext<?>(v5974)
  t128 = concat(0x0, (((~(v5991) & ~(v5995)) == 1) ? 0x1 : 0x0))
  t129 = zext<?>(v6007)
  t130 = zext<?>(v6018)
  t131 = zext<?>(v6027)
  t132 = (v6028 << 0x1f)
  t133 = (v5938 | v6038)
  t134 = zext<?>(v6052)
  t135 = zext<?>(v6060)
  t136 = (v6068 >> 0x3e)
  t137 = zext<?>(v6077)
  t138 = zext<?>(v6085)
  t139 = concat(extract<63:8>(v6086), ((v6099 == 1) ? 0x1 : 0x0))
  t140 = concat(0x0, ((((~(v5991) & ~(v5995)) == 1) ? 0x1 : 0x0) & ((v6099 == 1) ? 0x1 : 0x0)))
  t141 = concat(extract<63:8>(v6086), (((~(v6112) & ~(v6116)) == 1) ? 0x1 : 0x0))
  t142 = concat(extract<63:8>(v6086), ((((~(v6112) & ~(v6116)) == 1) ? 0x1 : 0x0) | ((((~(v5991) & ~(v5995)) == 1) ? 0x1 : 0x0) & ((v6099 == 1) ? 0x1 : 0x0))))
  t143 = concat(extract<63:8>(v6070), (extract<7:0>(v6070) + zext<?>(v6129)))
  t144 = concat(extract<63:8>(v6070), ((extract<7:0>(v6070) + zext<?>(v6129)) - (((((~(v6112) & ~(v6116)) == 1) ? 0x1 : 0x0) | ((((~(v5991) & ~(v5995)) == 1) ? 0x1 : 0x0) & ((v6099 == 1) ? 0x1 : 0x0))) + zext<?>(v6160))))
  t145 = (v6170 & v6045)
  t146 = zext<?>(v6188)
  t147 = (v6189 << 0x3e)
  t148 = (v6179 + v6191)
  t149 = (v6206 - v5820)
  t150 = (v6214 - v5850)
  t151 = (v5840 - v5850)
  t152 = -(v6283)
  t153 = zext<?>(v6321)
  t154 = zext<?>(v6324)
  t155 = zext<?>(v6332)
  t156 = zext<?>(v6343)
  t157 = zext<?>(v6348)
  t158 = zext<?>(v6356)
  t159 = zext<?>(v6365)
  t160 = zext<?>(v6368)
  t161 = zext<?>(v6377)
  t162 = (v6385 >> 0x1c)
  t163 = (v6394 >> 0x1b)
  t164 = zext<?>(v6405)
  t165 = concat(0x0, ((v6422 == 1) ? 0x1 : 0x0))
  t166 = concat(0x0, (((~(v6439) & ~(v6443)) == 1) ? 0x1 : 0x0))
  t167 = zext<?>(v6447)
  t168 = zext<?>(v6458)
  t169 = zext<?>(v6463)
  t170 = zext<?>(v6472)
  t171 = (v6473 << 0x1c)
  t172 = (v6378 | v6483)
  t173 = zext<?>(v6497)
  t174 = zext<?>(v6505)
  t175 = (v6515 >> 0x38)
  t176 = (v6513 >> 0x37)
  t177 = concat(extract<63:8>(v6524), (extract<7:0>(v6524) & 0xf3))
  t178 = concat(extract<63:8>(v6448), ((v6566 == 1) ? 0x1 : 0x0))
  t179 = concat(0x0, (((v6422 == 1) ? 0x1 : 0x0) & ((v6566 == 1) ? 0x1 : 0x0)))
  t180 = concat(extract<63:8>(v6448), ((v6581 == 1) ? 0x1 : 0x0))
  t181 = concat(extract<63:8>(v6448), (((v6581 == 1) ? 0x1 : 0x0) | (((v6422 == 1) ? 0x1 : 0x0) & ((v6566 == 1) ? 0x1 : 0x0))))
  t182 = concat(extract<63:8>(v6498), (((~(v6598) & ~(v6602)) == 1) ? 0x1 : 0x0))
  t183 = zext<?>(v6606)
  t184 = concat(0x92ccc, ((v6613 == 1) ? 0x1 : 0x0))
  t185 = concat(0x0, ((((~(v6439) & ~(v6443)) == 1) ? 0x1 : 0x0) & ((v6613 == 1) ? 0x1 : 0x0)))
  t186 = concat(0x0, (((((~(v6439) & ~(v6443)) == 1) ? 0x1 : 0x0) & ((v6613 == 1) ? 0x1 : 0x0)) | (((~(v6598) & ~(v6602)) == 1) ? 0x1 : 0x0)))
  t187 = concat(0x0, ((((((~(v6439) & ~(v6443)) == 1) ? 0x1 : 0x0) & ((v6613 == 1) ? 0x1 : 0x0)) | (((~(v6598) & ~(v6602)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6524) & 0xf3)))
  t188 = concat(extract<63:8>(v6448), ((((v6581 == 1) ? 0x1 : 0x0) | (((v6422 == 1) ? 0x1 : 0x0) & ((v6566 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6517)))
  t189 = concat(0x4676, (0xab * zext<16>(((((((~(v6439) & ~(v6443)) == 1) ? 0x1 : 0x0) & ((v6613 == 1) ? 0x1 : 0x0)) | (((~(v6598) & ~(v6602)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6524) & 0xf3)))))
  t190 = concat(extract<63:8>(v6448), (((((v6581 == 1) ? 0x1 : 0x0) | (((v6422 == 1) ? 0x1 : 0x0) & ((v6566 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6517)) + extract<7:0>((0xab * zext<16>(((((((~(v6439) & ~(v6443)) == 1) ? 0x1 : 0x0) & ((v6613 == 1) ? 0x1 : 0x0)) | (((~(v6598) & ~(v6602)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6524) & 0xf3)))))))
  t191 = concat(extract<63:8>(v6448), ((((((v6581 == 1) ? 0x1 : 0x0) | (((v6422 == 1) ? 0x1 : 0x0) & ((v6566 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6517)) + extract<7:0>((0xab * zext<16>(((((((~(v6439) & ~(v6443)) == 1) ? 0x1 : 0x0) & ((v6613 == 1) ? 0x1 : 0x0)) | (((~(v6598) & ~(v6602)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6524) & 0xf3)))))) + 0x79))
  t192 = zext<?>(v6670)
  t193 = (v6671 << 0x38)
  t194 = (v6490 & v6680)
  t195 = (v6682 | v6673)
  t196 = (v6689 + v6311)
  t197 = (v6301 + v6698)
  t198 = (v6311 + v2818)
  t199 = (v6710 - v6698)
  t200 = -(v6698)
  t201 = (v6736 | v5020)
  t202 = (v6745 * v6738)
  t203 = (v6702 + v6747)
  t204 = (v6726 - v6747)
  t205 = (v6718 - v6747)
  t206 = (v6903 - v6689)
  t207 = (v6905 * v6885)
  t208 = (v6913 + v6689)
  t209 = (v6936 - v6938)
  t210 = (v6940 * v6885)
  t211 = (v6948 + v6938)
  t212 = (v6971 * v6885)
  t213 = (v6973 + v6977)
  t214 = (v6979 + 0x1)
  t215 = concat(0x0, (((v5484 == 1) ? 0x1 : 0x0) & ((v5410 == 1) ? 0x1 : 0x0)))
  t216 = concat(0x0, ((((v5484 == 1) ? 0x1 : 0x0) & ((v5410 == 1) ? 0x1 : 0x0)) & ((v5338 == 1) ? 0x1 : 0x0)))
  t217 = zext<?>(v7092)
  t218 = (v7131 | v6734)
  t219 = (v7172 * v7165)
  t220 = (v7165 * v7178)
  t221 = extract<127:64>((zext<?>(v7165) * 0x733127157de4bc2a))
  t222 = (v7181 + v7174)
  t223 = (v6981 * v3216)
  t224 = (v7180 + v7208)
  t225 = ((v7218 + v7185) + zext<?>(v7212))
  t226 = (v7602 * v7611)
  t227 = (v7634 - v7619)
  t228 = (v7650 + v7642)
  t229 = (v7611 - v7619)
  t230 = (v7824 - v7804)
  t231 = (v7816 + v7848)
  t232 = -(v7848)
  t233 = (v7860 * v6833)
  t234 = (v7868 + v7852)
  t235 = (v7904 - v7895)
  t236 = (v7914 + v7906)
  t237 = (v7916 * v7934)
  t238 = (v7926 + v7936)
  t239 = (v7959 - v7961)
  t240 = (v7963 * v7934)
  t241 = (v7971 + v7961)
  t242 = (v7052 | v8202)
  t243 = (v8227 * v8204)
  t244 = (v8204 * v8211)
  t245 = (v8186 + v8233)
  t246 = (v8229 + zext<?>(v8239))
  t247 = (v8290 - v8233)
  t248 = (v8298 - (v8229 + zext<?>(v8308)))
  t249 = (v8245 + zext<?>(v8334))
  t250 = (v8406 + v8414)
  t251 = (v8446 - v8442)
  t252 = (v8462 * v8414)
  t253 = (v8464 + v8406)
  t254 = (v8492 - v8518)
  t255 = (v8522 - v8442)
  t256 = (v8500 - v8518)
  t257 = (v8538 - v8442)
  t258 = (v8454 - v8518)
  t259 = (v8554 + v8518)
  t260 = (v8530 * v8202)
  t261 = (v8546 - v8578)
  t262 = (v8562 - v8578)
  t263 = (v8570 + v8578)
  t264 = (v8626 + v8618)
  t265 = (v8924 - v8922)
  t266 = (v8934 + v8926)
  t267 = (v8936 * v8944)
  t268 = (v8950 - v8922)
  t269 = (v8952 - v8946)
  t270 = (v8970 + v8968)
  t271 = (v8980 + v8946)
  t272 = (v8996 + v8988)
  t273 = (v9113 * v8944)
  t274 = (v9103 - v9121)
  t275 = (v9133 + v9125)
  t276 = (v9155 + v9147)
  t277 = (v9193 + v9121)
  t278 = (v9225 + v9217)
  t279 = (v9227 + v5672)
  t280 = zext<?>(v9323)
  t281 = extract<63:56>(v2048)
  t282 = extract<55:48>(v2048)
  t283 = extract<47:40>(v2048)
  t284 = extract<39:32>(v2048)
  t285 = extract<31:24>(v2048)
  t286 = extract<23:16>(v2048)
  t287 = extract<15:8>(v2048)
  t288 = extract<63:56>(v2050)
  t289 = extract<55:48>(v2050)
  t290 = extract<47:40>(v2050)
  t291 = extract<39:32>(v2050)
  t292 = extract<31:24>(v2050)
  t293 = extract<23:16>(v2050)
  t294 = extract<15:8>(v2050)
  t295 = extract<63:56>(v2054)
  t296 = extract<55:48>(v2054)
  t297 = extract<47:40>(v2054)
  t298 = extract<39:32>(v2054)
  t299 = extract<31:24>(v2054)
  t300 = extract<23:16>(v2054)
  t301 = extract<15:8>(v2054)
  t302 = extract<63:56>(v2058)
  t303 = extract<55:48>(v2058)
  t304 = extract<47:40>(v2058)
  t305 = extract<39:32>(v2058)
  t306 = extract<31:24>(v2058)
  t307 = extract<23:16>(v2058)
  t308 = extract<15:8>(v2058)
  t309 = extract<63:56>(v2056)
  t310 = extract<55:48>(v2056)
  t311 = extract<47:40>(v2056)
  t312 = extract<39:32>(v2056)
  t313 = extract<31:24>(v2056)
  t314 = extract<23:16>(v2056)
  t315 = extract<15:8>(v2056)
  t316 = extract<63:56>(v2051)
  t317 = extract<55:48>(v2051)
  t318 = extract<47:40>(v2051)
  t319 = extract<39:32>(v2051)
  t320 = extract<31:24>(v2051)
  t321 = extract<23:16>(v2051)
  t322 = extract<15:8>(v2051)
  t323 = extract<63:56>(v2053)
  t324 = extract<55:48>(v2053)
  t325 = extract<47:40>(v2053)
  t326 = extract<39:32>(v2053)
  t327 = extract<31:24>(v2053)
  t328 = extract<23:16>(v2053)
  t329 = extract<15:8>(v2053)
  t330 = extract<63:56>(v2055)
  t331 = extract<55:48>(v2055)
  t332 = extract<47:40>(v2055)
  t333 = extract<39:32>(v2055)
  t334 = extract<31:24>(v2055)
  t335 = extract<23:16>(v2055)
  t336 = extract<15:8>(v2055)
  t337 = extract<63:56>(v2057)
  t338 = extract<55:48>(v2057)
  t339 = extract<47:40>(v2057)
  t340 = extract<39:32>(v2057)
  t341 = extract<31:24>(v2057)
  t342 = extract<23:16>(v2057)
  t343 = extract<15:8>(v2057)
  t344 = extract<63:56>(v2403)
  t345 = extract<55:48>(v2403)
  t346 = extract<47:40>(v2403)
  t347 = extract<39:32>(v2403)
  t348 = extract<31:24>(v2403)
  t349 = extract<23:16>(v2403)
  t350 = extract<15:8>(v2403)
  t351 = extract<63:56>(v2059)
  t352 = extract<55:48>(v2059)
  t353 = extract<47:40>(v2059)
  t354 = extract<39:32>(v2059)
  t355 = extract<31:24>(v2059)
  t356 = extract<23:16>(v2059)
  t357 = extract<15:8>(v2059)
  t358 = extract<63:56>(v2049)
  t359 = extract<55:48>(v2049)
  t360 = extract<47:40>(v2049)
  t361 = extract<39:32>(v2049)
  t362 = extract<31:24>(v2049)
  t363 = extract<23:16>(v2049)
  t364 = extract<15:8>(v2049)
  t365 = extract<63:56>(v2805)
  t366 = extract<55:48>(v2805)
  t367 = extract<47:40>(v2805)
  t368 = extract<39:32>(v2805)
  t369 = extract<31:24>(v2805)
  t370 = extract<23:16>(v2805)
  t371 = extract<15:8>(v2805)
  t372 = extract<63:56>(v2818)
  t373 = extract<55:48>(v2818)
  t374 = extract<47:40>(v2818)
  t375 = extract<39:32>(v2818)
  t376 = extract<31:24>(v2818)
  t377 = extract<23:16>(v2818)
  t378 = extract<15:8>(v2818)
  t379 = extract<63:56>(v2993)
  t380 = extract<55:48>(v2993)
  t381 = extract<47:40>(v2993)
  t382 = extract<39:32>(v2993)
  t383 = extract<31:24>(v2993)
  t384 = extract<23:16>(v2993)
  t385 = extract<15:8>(v2993)
  t386 = extract<63:56>(v3006)
  t387 = extract<55:48>(v3006)
  t388 = extract<47:40>(v3006)
  t389 = extract<39:32>(v3006)
  t390 = extract<31:24>(v3006)
  t391 = extract<23:16>(v3006)
  t392 = extract<15:8>(v3006)
  t393 = extract<63:56>(v3047)
  t394 = extract<55:48>(v3047)
  t395 = extract<47:40>(v3047)
  t396 = extract<39:32>(v3047)
  t397 = extract<31:24>(v3047)
  t398 = extract<23:16>(v3047)
  t399 = extract<15:8>(v3047)
  t400 = extract<63:56>(v3073)
  t401 = extract<55:48>(v3073)
  t402 = extract<47:40>(v3073)
  t403 = extract<39:32>(v3073)
  t404 = extract<31:24>(v3073)
  t405 = extract<23:16>(v3073)
  t406 = extract<15:8>(v3073)
  t407 = extract<63:56>(v3086)
  t408 = extract<55:48>(v3086)
  t409 = extract<47:40>(v3086)
  t410 = extract<39:32>(v3086)
  t411 = extract<31:24>(v3086)
  t412 = extract<23:16>(v3086)
  t413 = extract<15:8>(v3086)
  t414 = extract<63:56>(v3099)
  t415 = extract<55:48>(v3099)
  t416 = extract<47:40>(v3099)
  t417 = extract<39:32>(v3099)
  t418 = extract<31:24>(v3099)
  t419 = extract<23:16>(v3099)
  t420 = extract<15:8>(v3099)
  t421 = extract<63:56>(v3112)
  t422 = extract<55:48>(v3112)
  t423 = extract<47:40>(v3112)
  t424 = extract<39:32>(v3112)
  t425 = extract<31:24>(v3112)
  t426 = extract<23:16>(v3112)
  t427 = extract<15:8>(v3112)
  t428 = extract<63:56>(v3151)
  t429 = extract<55:48>(v3151)
  t430 = extract<47:40>(v3151)
  t431 = extract<39:32>(v3151)
  t432 = extract<31:24>(v3151)
  t433 = extract<23:16>(v3151)
  t434 = extract<15:8>(v3151)
  t435 = extract<63:56>(v5104)
  t436 = extract<55:48>(v5104)
  t437 = extract<47:40>(v5104)
  t438 = extract<39:32>(v5104)
  t439 = extract<31:24>(v5104)
  t440 = extract<23:16>(v5104)
  t441 = extract<15:8>(v5104)
  t442 = (extract<31:0>(v5051) & 0x1)
  t443 = extract<63:56>(v5253)
  t444 = extract<55:48>(v5253)
  t445 = extract<47:40>(v5253)
  t446 = extract<39:32>(v5253)
  t447 = extract<31:24>(v5252)
  t448 = extract<23:16>(v5252)
  t449 = extract<15:8>(v5252)
  t450 = (v5323 - v5330)
  t451 = (v5395 - v5402)
  t452 = ((v5410 == 1) ? 0x1 : 0x0)
  t453 = (v5469 - v5476)
  t454 = ((v5484 == 1) ? 0x1 : 0x0)
  t455 = extract<63:56>(v5541)
  t456 = extract<55:48>(v5541)
  t457 = extract<47:40>(v5541)
  t458 = extract<39:32>(v5541)
  t459 = extract<31:24>(v5541)
  t460 = extract<23:16>(v5541)
  t461 = extract<15:8>(v5541)
  t462 = extract<31:0>(v5412)
  t463 = ((((v5410 == 1) ? 0x1 : 0x0) & ((v5338 == 1) ? 0x1 : 0x0)) & ((v5484 == 1) ? 0x1 : 0x0))
  t464 = zext<?>(v5646)
  t465 = extract<63:56>(v5672)
  t466 = extract<55:48>(v5672)
  t467 = extract<47:40>(v5672)
  t468 = extract<39:32>(v5672)
  t469 = extract<31:24>(v5672)
  t470 = extract<23:16>(v5672)
  t471 = extract<15:8>(v5672)
  t472 = extract<31:0>(v5864)
  t473 = (v5866 & 0x7fffffff)
  t474 = (v5879 & 0x23a5dd26)
  t475 = (v5882 + v5882)
  t476 = (0x23a5dd26 + extract<31:0>(v5864))
  t477 = (v5899 & 0x7fffffff)
  t478 = -(v5890)
  t479 = extract<31:0>((v5864 + v5917))
  t480 = (v5925 + 0x23a5dd26)
  t481 = (v5928 & 0x7fffffff)
  t482 = extract<31:0>(v5947)
  t483 = (v5954 & 0x7fffffff)
  t484 = (extract<31:0>(v5967) & 0x3f6e27e6)
  t485 = (v5937 - v5908)
  t486 = (v5908 - v5869)
  t487 = ((extract<31:0>(v5947) + 0x5fb713f3) + zext<?>(v6001))
  t488 = (v6007 - v5974)
  t489 = (v6018 - extract<31:0>(v5997))
  t490 = (v6027 & 0x7fffffff)
  t491 = (v6007 & 0x7fffffff)
  t492 = (v5974 | extract<31:0>(v5997))
  t493 = -(v6077)
  t494 = (v6085 & 0x7fffffff)
  t495 = (v6052 - v6060)
  t496 = (v6060 - v5957)
  t497 = ((extract<7:0>(v6070) + zext<?>(v6129)) - (((((~(v6112) & ~(v6116)) == 1) ? 0x1 : 0x0) | ((((~(v5991) & ~(v5995)) == 1) ? 0x1 : 0x0) & ((v6099 == 1) ? 0x1 : 0x0))) + zext<?>(v6160)))
  t498 = zext<?>(v6187)
  t499 = extract<63:56>(v6262)
  t500 = extract<55:48>(v6262)
  t501 = extract<47:40>(v6262)
  t502 = extract<39:32>(v6262)
  t503 = extract<31:24>(v6262)
  t504 = extract<23:16>(v6262)
  t505 = extract<15:8>(v6262)
  t506 = extract<31:0>(v6319)
  t507 = (v6321 & 0x5acc7eb)
  t508 = (v6324 + v6324)
  t509 = extract<31:0>((v6319 + v6341))
  t510 = (v6343 & 0xfffffff)
  t511 = -(v6332)
  t512 = extract<31:0>((v6319 + v6357))
  t513 = (v6365 + 0xdacc7eb)
  t514 = (v6368 & 0xfffffff)
  t515 = (extract<31:0>(v6398) & 0x2599807)
  t516 = (v6348 - 0xdacc7eb)
  t517 = (v6377 - v6348)
  t518 = (extract<31:0>(v6387) + extract<31:0>(v6428))
  t519 = extract<31:0>((v6448 + v6456))
  t520 = (v6458 - v6405)
  t521 = (v6463 - extract<31:0>(v6445))
  t522 = (v6458 & 0xfffffff)
  t523 = (v6472 & 0xfffffff)
  t524 = (v6447 & 0xfffffff)
  t525 = (v6497 - 0x92ccc03)
  t526 = (v6505 - v6497)
  t527 = (v6405 + extract<31:0>(v6445))
  t528 = ((((((v6581 == 1) ? 0x1 : 0x0) | (((v6422 == 1) ? 0x1 : 0x0) & ((v6566 == 1) ? 0x1 : 0x0))) + extract<7:0>(v6517)) + extract<7:0>((0xab * zext<16>(((((((~(v6439) & ~(v6443)) == 1) ? 0x1 : 0x0) & ((v6613 == 1) ? 0x1 : 0x0)) | (((~(v6598) & ~(v6602)) == 1) ? 0x1 : 0x0)) + (extract<7:0>(v6524) & 0xf3)))))) + 0x79)
  t529 = zext<?>(v6669)
  t530 = extract<63:56>(v6885)
  t531 = extract<55:48>(v6885)
  t532 = extract<47:40>(v6885)
  t533 = extract<39:32>(v6885)
  t534 = extract<31:24>(v6885)
  t535 = extract<23:16>(v6885)
  t536 = extract<15:8>(v6885)
  t537 = extract<63:56>(v6917)
  t538 = extract<55:48>(v6917)
  t539 = extract<47:40>(v6917)
  t540 = extract<39:32>(v6917)
  t541 = extract<31:24>(v6917)
  t542 = extract<23:16>(v6917)
  t543 = extract<15:8>(v6917)
  t544 = extract<63:56>(v6952)
  t545 = extract<55:48>(v6952)
  t546 = extract<47:40>(v6952)
  t547 = extract<39:32>(v6952)
  t548 = extract<31:24>(v6952)
  t549 = extract<23:16>(v6952)
  t550 = extract<15:8>(v6952)
  t551 = ((((v5484 == 1) ? 0x1 : 0x0) & ((v5410 == 1) ? 0x1 : 0x0)) & ((v5338 == 1) ? 0x1 : 0x0))
  t552 = zext<?>(v7091)
  t553 = extract<63:56>(v7145)
  t554 = extract<55:48>(v7145)
  t555 = extract<47:40>(v7145)
  t556 = extract<39:32>(v7145)
  t557 = extract<31:24>(v7145)
  t558 = extract<23:16>(v7145)
  t559 = extract<15:8>(v7145)
  t560 = extract<63:56>(v7193)
  t561 = extract<55:48>(v7193)
  t562 = extract<47:40>(v7193)
  t563 = extract<39:32>(v7193)
  t564 = extract<31:24>(v7193)
  t565 = extract<23:16>(v7193)
  t566 = extract<15:8>(v7193)
  t567 = extract<63:56>(v7467)
  t568 = extract<55:48>(v7467)
  t569 = extract<47:40>(v7467)
  t570 = extract<39:32>(v7467)
  t571 = extract<31:24>(v7467)
  t572 = extract<23:16>(v7467)
  t573 = extract<15:8>(v7467)
  t574 = extract<63:56>(v7482)
  t575 = extract<55:48>(v7482)
  t576 = extract<47:40>(v7482)
  t577 = extract<39:32>(v7482)
  t578 = extract<31:24>(v7482)
  t579 = extract<23:16>(v7482)
  t580 = extract<15:8>(v7482)
  t581 = extract<63:56>(v6803)
  t582 = extract<55:48>(v6803)
  t583 = extract<47:40>(v6803)
  t584 = extract<39:32>(v6803)
  t585 = extract<31:24>(v6803)
  t586 = extract<23:16>(v6803)
  t587 = extract<15:8>(v6803)
  t588 = extract<63:56>(v7506)
  t589 = extract<55:48>(v7506)
  t590 = extract<47:40>(v7506)
  t591 = extract<39:32>(v7506)
  t592 = extract<31:24>(v7506)
  t593 = extract<23:16>(v7506)
  t594 = extract<15:8>(v7506)
  t595 = extract<63:56>(v7519)
  t596 = extract<55:48>(v7519)
  t597 = extract<47:40>(v7519)
  t598 = extract<39:32>(v7519)
  t599 = extract<31:24>(v7519)
  t600 = extract<23:16>(v7519)
  t601 = extract<15:8>(v7519)
  t602 = extract<63:56>(v7532)
  t603 = extract<55:48>(v7532)
  t604 = extract<47:40>(v7532)
  t605 = extract<39:32>(v7532)
  t606 = extract<31:24>(v7532)
  t607 = extract<23:16>(v7532)
  t608 = extract<15:8>(v7532)
  t609 = extract<63:56>(v7694)
  t610 = extract<55:48>(v7694)
  t611 = extract<47:40>(v7694)
  t612 = extract<39:32>(v7694)
  t613 = extract<31:24>(v7694)
  t614 = extract<23:16>(v7694)
  t615 = extract<15:8>(v7694)
  t616 = extract<63:56>(v7872)
  t617 = extract<55:48>(v7872)
  t618 = extract<47:40>(v7872)
  t619 = extract<39:32>(v7872)
  t620 = extract<31:24>(v7872)
  t621 = extract<23:16>(v7872)
  t622 = extract<15:8>(v7872)
  t623 = extract<63:56>(v7940)
  t624 = extract<55:48>(v7940)
  t625 = extract<47:40>(v7940)
  t626 = extract<39:32>(v7940)
  t627 = extract<31:24>(v7940)
  t628 = extract<23:16>(v7940)
  t629 = extract<15:8>(v7940)
  t630 = extract<63:56>(v7975)
  t631 = extract<55:48>(v7975)
  t632 = extract<47:40>(v7975)
  t633 = extract<39:32>(v7975)
  t634 = extract<31:24>(v7975)
  t635 = extract<23:16>(v7975)
  t636 = extract<15:8>(v7975)
  t637 = extract<63:56>(v8350)
  t638 = extract<55:48>(v8350)
  t639 = extract<47:40>(v8350)
  t640 = extract<39:32>(v8350)
  t641 = extract<31:24>(v8350)
  t642 = extract<23:16>(v8350)
  t643 = extract<15:8>(v8350)
  t644 = extract<63:56>(v8332)
  t645 = extract<55:48>(v8332)
  t646 = extract<47:40>(v8332)
  t647 = extract<39:32>(v8332)
  t648 = extract<31:24>(v8332)
  t649 = extract<23:16>(v8332)
  t650 = extract<15:8>(v8332)
  t651 = extract<63:56>(v8340)
  t652 = extract<55:48>(v8340)
  t653 = extract<47:40>(v8340)
  t654 = extract<39:32>(v8340)
  t655 = extract<31:24>(v8340)
  t656 = extract<23:16>(v8340)
  t657 = extract<15:8>(v8340)
  t658 = extract<63:56>(v8640)
  t659 = extract<55:48>(v8640)
  t660 = extract<47:40>(v8640)
  t661 = extract<39:32>(v8640)
  t662 = extract<31:24>(v8640)
  t663 = extract<23:16>(v8640)
  t664 = extract<15:8>(v8640)
  t665 = extract<63:56>(v9012)
  t666 = extract<55:48>(v9012)
  t667 = extract<47:40>(v9012)
  t668 = extract<39:32>(v9012)
  t669 = extract<31:24>(v9012)
  t670 = extract<23:16>(v9012)
  t671 = extract<15:8>(v9012)
  t672 = concat(v8375, v8376, v8377, v8378, v8379, v8380, v8381, v8382, v8364, v8365, v8366, v8367, v8368, v8369, v8370, v8371)
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x140216cbd: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1422e1f50: mov rbp, rsp
    rbp = v2770;

    // 0x1422e1f5a: mov rax, qword ptr [r12]
    rax = v2710;

    // 0x1422e1f65: mov rax, qword ptr [r12 + 8]
    rax = v2048;

    // 0x1422e1f6e: mov rax, qword ptr [r12 + 0x30]
    rax = v2050;

    // 0x1422e1f7a: mov rdi, qword ptr [r12 + 0xc0]
    rdi = v2390;

    // 0x1422e1f82: mov r10, qword ptr [r12 + 0x198]
    r10 = v2731;

    // 0x1422e1f9c: mov r14, rdx
    r14 = v2852;

    // 0x1422e1fea: mov r15, rdx
    r15 = v2908;

    // 0x1422e200a: imul rsi, rcx
    rsi = v2948;

    // 0x1422e2016: mov rbx, rdi
    rbx = v2831;

    // 0x1422e2023: mov rcx, qword ptr [r12 + 0x50]
    rcx = v2054;

    // 0x1422e202c: mov rcx, qword ptr [r12 + 0x88]
    rcx = v2058;

    // 0x1422e2038: mov rdx, qword ptr [r12 + 0xa8]
    rdx = v2315;

    // 0x1422e205e: mov rcx, qword ptr [r12 + 0xe8]
    rcx = v2051;

    // 0x1422e206d: mov rcx, qword ptr [r12 + 0xf0]
    rcx = v2406;

    // 0x1422e207c: mov rcx, qword ptr [r12 + 0x100]
    rcx = v2055;

    // 0x1422e208b: mov rcx, qword ptr [r12 + 0x120]
    rcx = v2057;

    // 0x1422e2097: mov r11, qword ptr [r12 + 0x150]
    r11 = v2403;

    // 0x1422e20a6: mov rcx, qword ptr [r12 + 0x158]
    rcx = v2059;

    // 0x1422e20d3: mov rcx, qword ptr [r12 + 0x170]
    rcx = v2049;

    // 0x1422e2122: mov rsi, rdx
    rsi = v3019;

    // 0x1422e2125: mov r9, rdx
    r9 = v3019;

    // 0x1422e213f: mov rdx, rsi
    rdx = v3218;

    // 0x1422e216c: imul rsi, r8
    rsi = v3285;

    // 0x1422e2170: lea rdx, [rcx + r11]
    rdx = t1;

    // 0x1422e2174: sub rdx, rsi
    rdx = t2;

    // 0x1422e218a: mov rsi, r15
    rsi = v2926;

    // 0x1422e218d: imul rdx, r15
    rdx = v3309;

    // 0x1422e2191: sub rcx, rdx
    rcx = t3;

    // 0x1422e2194: add rax, rdx
    rax = t4;

    // 0x1422e219b: add rax, rcx
    rax = v3371;

    // 0x1422e21bd: mov rax, r9
    rax = v3216;

    // 0x1422e21f8: imul r15, r8
    r15 = v3461;

    // 0x1422e221c: imul rcx, rsi
    rcx = v3500;

    // 0x1422e2220: mov r11, rsi
    r11 = v3357;

    // 0x1422e2255: add r15, rdx
    r15 = v3568;

    // 0x1422e2286: imul rdx, r8
    rdx = v3638;

    // 0x1422e228a: mov r15, r8
    r15 = v2873;

    // 0x1422e22b1: mov r12, r10
    r12 = v2833;

    // 0x1422e22b7: imul rsi, r11
    rsi = v3672;

    // 0x1422e22db: mov r9, rax
    r9 = v3731;

    // 0x1422e22e8: mov rsi, r13
    rsi = v2962;

    // 0x1422e22f2: mov rcx, rsi
    rcx = v3752;

    // 0x1422e22f9: mov r8, rsi
    r8 = v3752;

    // 0x1422e2307: add r9, rdx
    r9 = v3781;

    // 0x1422e2315: mov r10, r8
    r10 = v3811;

    // 0x1422e2322: mov rdx, r13
    rdx = v2962;

    // 0x1422e232c: mov rcx, rdx
    rcx = v3828;

    // 0x1422e2333: mov rsi, rdx
    rsi = v3828;

    // 0x1422e2347: mov r8, r13
    r8 = v2962;

    // 0x1422e2351: mov rcx, r8
    rcx = v3868;

    // 0x1422e2358: mov r9, r8
    r9 = v3868;

    // 0x1422e23b4: mov r8, r13
    r8 = v2962;

    // 0x1422e23be: mov rcx, r8
    rcx = v4005;

    // 0x1422e23c5: mov r9, r8
    r9 = v4005;

    // 0x1422e240b: mov rcx, r13
    rcx = v4106;

    // 0x1422e2412: mov r9, r13
    r9 = v4106;

    // 0x1422e244a: mov r11, rcx
    r11 = v4187;

    // 0x1422e245b: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3192;

    // 0x1422e2462: mov rdi, rsi
    rdi = v4209;

    // 0x1422e2465: xor rdi, rax
    rdi = v4207;

    // 0x1422e246c: mov rcx, rdi
    rcx = v4220;

    // 0x1422e2473: mov r8, rdi
    r8 = v4220;

    // 0x1422e247d: mov r9, rsi
    r9 = v4209;

    // 0x1422e2480: mov rbx, rsi
    rbx = v4209;

    // 0x1422e248d: xor r9, r10
    r9 = v4253;

    // 0x1422e2494: mov rcx, r9
    rcx = v4262;

    // 0x1422e249b: mov rsi, r9
    rsi = v4262;

    // 0x1422e24ce: sub rdi, rdx
    rdi = v4337;

    // 0x1422e24db: imul rdi, rax
    rdi = v4339;

    // 0x1422e24fb: mov r11, rax
    r11 = v4398;

    // 0x1422e2505: mov rax, rbx
    rax = v4251;

    // 0x1422e2512: xor rax, r8
    rax = v4415;

    // 0x1422e2519: mov rcx, rax
    rcx = v4424;

    // 0x1422e2520: mov r9, rax
    r9 = v4424;

    // 0x1422e2550: mov rax, rbx
    rax = v4251;

    // 0x1422e2553: mov r10, rbx
    r10 = v4251;

    // 0x1422e2560: xor rax, r8
    rax = v4501;

    // 0x1422e2567: mov rcx, rax
    rcx = v4510;

    // 0x1422e256e: mov r9, rax
    r9 = v4510;

    // 0x1422e25ad: mov rax, r10
    rax = v4499;

    // 0x1422e25ba: xor rax, r8
    rax = v4613;

    // 0x1422e25c1: mov rcx, rax
    rcx = v4622;

    // 0x1422e25c8: mov r9, rax
    r9 = v4622;

    // 0x1422e25dc: add rdi, rdx
    rdi = v4360;

    // 0x1422e260a: mov rsi, qword ptr [rbp - 0x60]
    rsi = v2993;

    // 0x1422e260e: mov r8, rsi
    r8 = v4721;

    // 0x1422e2611: xor r8, rax
    r8 = t5;

    // 0x1422e2614: imul r8, rax
    r8 = t6;

    // 0x1422e2618: mov rcx, r8
    rcx = v4732;

    // 0x1422e261b: shr rcx, 0x3c
    rcx = t7;

    // 0x1422e261f: mov rdx, r8
    rdx = v4732;

    // 0x1422e2622: shr rdx, 0x20
    rdx = t8;

    // 0x1422e2626: shr rdx, cl
    rdx = t9;

    // 0x1422e2629: add r15, rdi
    r15 = v4669;

    // 0x1422e262c: xor rdx, r8
    rdx = t10;

    // 0x1422e262f: imul rdx, rax
    rdx = t11;

    // 0x1422e263d: mov rdi, rsi
    rdi = v4721;

    // 0x1422e2640: xor rdi, rax
    rdi = t12;

    // 0x1422e2643: imul rdi, rax
    rdi = t13;

    // 0x1422e2647: mov rcx, rdi
    rcx = v4791;

    // 0x1422e264a: shr rcx, 0x3c
    rcx = t14;

    // 0x1422e264e: mov r8, rdi
    r8 = v4791;

    // 0x1422e2651: shr r8, 0x20
    r8 = t15;

    // 0x1422e2655: shr r8, cl
    r8 = t16;

    // 0x1422e2658: xor r8, rdi
    r8 = t17;

    // 0x1422e265b: imul r8, rax
    r8 = t18;

    // 0x1422e265f: xor r8, rdx
    r8 = t19;

    // 0x1422e266c: xor rdi, r8
    rdi = t20;

    // 0x1422e2679: mov r9, rsi
    r9 = v4721;

    // 0x1422e267c: xor r9, r8
    r9 = t21;

    // 0x1422e267f: imul r9, r8
    r9 = t22;

    // 0x1422e2683: mov rcx, r9
    rcx = v4858;

    // 0x1422e2686: shr rcx, 0x3c
    rcx = t23;

    // 0x1422e268a: mov rax, r9
    rax = v4858;

    // 0x1422e268d: shr rax, 0x20
    rax = t24;

    // 0x1422e2691: shr rax, cl
    rax = t25;

    // 0x1422e2694: xor rax, r9
    rax = t26;

    // 0x1422e2697: imul rax, r8
    rax = t27;

    // 0x1422e269b: xor rax, rdx
    rax = t28;

    // 0x1422e26a8: mov r9, rsi
    r9 = v4721;

    // 0x1422e26ab: xor r9, r8
    r9 = t29;

    // 0x1422e26ae: imul r9, r8
    r9 = t30;

    // 0x1422e26b2: mov rcx, r9
    rcx = v4916;

    // 0x1422e26b5: shr rcx, 0x3c
    rcx = t31;

    // 0x1422e26b9: mov r10, r9
    r10 = v4916;

    // 0x1422e26bc: shr r10, 0x20
    r10 = t32;

    // 0x1422e26c0: shr r10, cl
    r10 = t33;

    // 0x1422e26cd: xor rcx, rax
    rcx = t34;

    // 0x1422e26d0: or rcx, rdi
    rcx = t35;

    // 0x1422e26d3: xor r10, r9
    r10 = t36;

    // 0x1422e26d6: imul r10, r8
    r10 = t37;

    // 0x1422e26da: xor r10, rdx
    r10 = t38;

    // 0x1422e26e7: xor rax, r10
    rax = t39;

    // 0x1422e26f1: mov rdi, qword ptr [rbp - 0x40]
    rdi = v3357;

    // 0x1422e270d: imul r14, r8
    r14 = v5012;

    // 0x1422e2714: or rax, rcx
    rax = t40;

    // 0x1422e2717: sete r11b
    r11 = t41;

    // 0x1422e2725: mov r8, rsi
    r8 = v4721;

    // 0x1422e2728: xor r8, rax
    r8 = t42;

    // 0x1422e272b: imul r8, rax
    r8 = t43;

    // 0x1422e272f: mov rcx, r8
    rcx = v5064;

    // 0x1422e2732: shr rcx, 0x3c
    rcx = t44;

    // 0x1422e2736: mov r9, r8
    r9 = v5064;

    // 0x1422e2739: shr r9, 0x20
    r9 = t45;

    // 0x1422e273d: shr r9, cl
    r9 = t46;

    // 0x1422e2740: xor r9, r8
    r9 = t47;

    // 0x1422e2743: imul r9, rax
    r9 = t48;

    // 0x1422e2747: xor r9, rdx
    r9 = t49;

    // 0x1422e2751: mov rax, r9
    rax = v5104;

    // 0x1422e2754: sub rax, r15
    rax = t50;

    // 0x1422e2757: sub rax, r14
    rax = t51;

    // 0x1422e2764: mov r10, rsi
    r10 = v4721;

    // 0x1422e2767: xor r10, r8
    r10 = t52;

    // 0x1422e276a: imul r10, r8
    r10 = t53;

    // 0x1422e276e: mov rcx, r10
    rcx = v5151;

    // 0x1422e2771: shr rcx, 0x3c
    rcx = t54;

    // 0x1422e2775: mov rdx, r10
    rdx = v5151;

    // 0x1422e2778: shr rdx, 0x20
    rdx = t55;

    // 0x1422e277c: shr rdx, cl
    rdx = t56;

    // 0x1422e2789: add r9, rax
    r9 = t57;

    // 0x1422e278c: xor rdx, r10
    rdx = t58;

    // 0x1422e278f: imul rdx, r8
    rdx = t59;

    // 0x1422e279d: mov r8, rsi
    r8 = v4721;

    // 0x1422e27a0: xor r8, rax
    r8 = t60;

    // 0x1422e27a3: imul r8, rax
    r8 = t61;

    // 0x1422e27a7: mov rcx, r8
    rcx = v5212;

    // 0x1422e27aa: shr rcx, 0x3c
    rcx = t62;

    // 0x1422e27ae: mov rbx, r8
    rbx = v5212;

    // 0x1422e27b1: shr rbx, 0x20
    rbx = t63;

    // 0x1422e27b5: shr rbx, cl
    rbx = t64;

    // 0x1422e27b8: xor rbx, r8
    rbx = t65;

    // 0x1422e27bb: imul rbx, rax
    rbx = t66;

    // 0x1422e27bf: and r11d, edi
    r11 = t67;

    // 0x1422e27c6: imul r9, r11
    r9 = t68;

    // 0x1422e27cd: mov r12, qword ptr [rbp - 0x30]
    r12 = v2854;

    // 0x1422e27d4: lea r10, [r14 + r9]
    r10 = t69;

    // 0x1422e27d8: add r10, r15
    r10 = t70;

    // 0x1422e27e5: sub r11, r10
    r11 = t71;

    // 0x1422e27f3: xor rdx, rbx
    rdx = t72;

    // 0x1422e2811: mov rdx, rsi
    rdx = v4721;

    // 0x1422e2814: xor rdx, rax
    rdx = t73;

    // 0x1422e2817: imul rdx, rax
    rdx = t74;

    // 0x1422e281b: mov rcx, rdx
    rcx = v5355;

    // 0x1422e281e: shr rcx, 0x3c
    rcx = t75;

    // 0x1422e2822: mov r8, rdx
    r8 = v5355;

    // 0x1422e2825: shr r8, 0x20
    r8 = t76;

    // 0x1422e2829: shr r8, cl
    r8 = t77;

    // 0x1422e282c: xor r8, rdx
    r8 = t78;

    // 0x1422e282f: imul r8, rax
    r8 = t79;

    // 0x1422e2833: xor r8, rbx
    r8 = t80;

    // 0x1422e2843: sete r13b
    r13 = t81;

    // 0x1422e2855: mov rdx, rsi
    rdx = v4721;

    // 0x1422e2858: xor rdx, rax
    rdx = t82;

    // 0x1422e285b: imul rdx, rax
    rdx = t83;

    // 0x1422e285f: mov rcx, rdx
    rcx = v5429;

    // 0x1422e2862: shr rcx, 0x3c
    rcx = t84;

    // 0x1422e2866: mov r8, rdx
    r8 = v5429;

    // 0x1422e2869: shr r8, 0x20
    r8 = t85;

    // 0x1422e286d: shr r8, cl
    r8 = t86;

    // 0x1422e2870: xor r8, rdx
    r8 = t87;

    // 0x1422e2873: imul r8, rax
    r8 = t88;

    // 0x1422e2877: xor r8, rbx
    r8 = t89;

    // 0x1422e2887: sete dil
    rdi = t90;

    // 0x1422e2899: xor rsi, rax
    rsi = t91;

    // 0x1422e289c: imul rsi, rax
    rsi = t92;

    // 0x1422e28a0: mov rcx, rsi
    rcx = v5501;

    // 0x1422e28a3: shr rcx, 0x3c
    rcx = t93;

    // 0x1422e28a7: mov r8, rsi
    r8 = v5501;

    // 0x1422e28aa: shr r8, 0x20
    r8 = t94;

    // 0x1422e28ae: shr r8, cl
    r8 = t95;

    // 0x1422e28b1: xor r8, rsi
    r8 = t96;

    // 0x1422e28b4: imul r8, rax
    r8 = t97;

    // 0x1422e28b8: xor r8, rbx
    r8 = t98;

    // 0x1422e28c2: mov rax, r8
    rax = v5541;

    // 0x1422e28c5: sub rax, r15
    rax = t99;

    // 0x1422e28c8: sub rax, r14
    rax = t100;

    // 0x1422e28cb: sub rax, r9
    rax = t101;

    // 0x1422e28ce: sub rax, r11
    rax = v5577;

    // 0x1422e28db: add rcx, rax
    rcx = t102;

    // 0x1422e28de: add r10, qword ptr [rbp - 0xf0]
    r10 = t103;

    // 0x1422e28e5: add r10, r11
    r10 = v5603;

    // 0x1422e28f2: add rdx, r10
    rdx = t104;

    // 0x1422e28f5: mov eax, r13d
    rax = t105;

    // 0x1422e28f8: and al, byte ptr [rbp - 0x38]
    rax = t106;

    // 0x1422e28fb: and al, dil
    rax = t107;

    // 0x1422e28fe: movzx eax, al
    rax = t108;

    // 0x1422e290c: add rdx, rcx
    rdx = v5621;

    // 0x1422e2916: mov r11, qword ptr [rbp - 0x10]
    r11 = v2805;

    // 0x1422e291a: mov rdx, qword ptr [rbp - 0xc8]
    rdx = v3393;

    // 0x1422e2921: sub r11, rdx
    r11 = v5691;

    // 0x1422e2924: mov rax, r11
    rax = v5695;

    // 0x1422e292c: mov rcx, qword ptr [rbp - 0x18]
    rcx = v3689;

    // 0x1422e2936: mov rsi, qword ptr [rbp - 0xa8]
    rsi = v3192;

    // 0x1422e2940: mov rcx, qword ptr [rbp - 0xd8]
    rcx = v4697;

    // 0x1422e2947: or rcx, qword ptr [rbp - 0xe0]
    rcx = v4347;

    // 0x1422e2955: add rdx, rax
    rdx = v5705;

    // 0x1422e2958: sub rsi, rdx
    rsi = v5728;

    // 0x1422e295f: add rax, rsi
    rax = v5771;

    // 0x1422e2962: sub r11, rax
    r11 = v5695;

    // 0x1422e2965: mov r10, qword ptr [rbp - 0x48]
    r10 = v3086;

    // 0x1422e2970: sub r10, rdx
    r10 = v5791;

    // 0x1422e2973: sub r10, rsi
    r10 = v5804;

    // 0x1422e2976: imul r10, qword ptr [rbp - 0x70]
    r10 = v5812;

    // 0x1422e297b: add rdx, rsi
    rdx = v5771;

    // 0x1422e297e: add rdx, r10
    rdx = v5820;

    // 0x1422e2981: sub r11, r10
    r11 = t109;

    // 0x1422e2984: mov r9, r11
    r9 = v5840;

    // 0x1422e2987: imul r9, qword ptr [rbp - 0x50]
    r9 = t110;

    // 0x1422e298c: add rdx, r9
    rdx = t111;

    // 0x1422e2994: mov r15, qword ptr [rbp - 0x68]
    r15 = v3006;

    // 0x1422e2998: mov r8d, r15d
    r8 = t112;

    // 0x1422e299b: and r8d, ebx
    r8 = t113;

    // 0x1422e29a4: mov eax, r15d
    rax = t114;

    // 0x1422e29a7: and eax, r12d
    rax = t115;

    // 0x1422e29aa: add eax, eax
    rax = t116;

    // 0x1422e29ac: add r12d, r15d
    r12 = t117;

    // 0x1422e29af: and r12d, ebx
    r12 = t118;

    // 0x1422e29b2: neg eax
    rax = t119;

    // 0x1422e29b4: lea edi, [r15 + rax]
    rdi = t120;

    // 0x1422e29b8: add edi, 0x23a5dd26
    rdi = t121;

    // 0x1422e29be: and edi, ebx
    rdi = t122;

    // 0x1422e29c0: mov r14, r15
    r14 = v5864;

    // 0x1422e29c3: shr r14, 0x1f
    r14 = t123;

    // 0x1422e29c7: mov r13d, r14d
    r13 = t124;

    // 0x1422e29ca: and r13d, ebx
    r13 = t125;

    // 0x1422e29cd: mov rax, r15
    rax = v5864;

    // 0x1422e29d0: shr rax, 0x1e
    rax = t126;

    // 0x1422e29d4: and eax, 0x3f6e27e6
    rax = t127;

    // 0x1422e29de: seta cl
    rcx = t128;

    // 0x1422e29e4: adc r14d, 0x5fb713f3
    r14 = t129;

    // 0x1422e29eb: mov r8d, r14d
    r8 = t129;

    // 0x1422e29ee: sub r8d, eax
    r8 = t130;

    // 0x1422e29f1: sub r8d, ecx
    r8 = t131;

    // 0x1422e29f4: mov r12d, r8d
    r12 = t131;

    // 0x1422e29f7: shl r8, 0x1f
    r8 = t132;

    // 0x1422e29fb: or rdi, r8
    rdi = t133;

    // 0x1422e29fe: and r12d, ebx
    r12 = t134;

    // 0x1422e2a01: and r14d, ebx
    r14 = t135;

    // 0x1422e2a04: mov r8, r15
    r8 = v5864;

    // 0x1422e2a07: shr r8, 0x3e
    r8 = t136;

    // 0x1422e2a0b: or eax, ecx
    rax = t137;

    // 0x1422e2a0d: neg eax
    rax = t138;

    // 0x1422e2a14: sete al
    rax = t139;

    // 0x1422e2a17: and cl, al
    rcx = t140;

    // 0x1422e2a1c: seta al
    rax = t141;

    // 0x1422e2a1f: or al, cl
    rax = t142;

    // 0x1422e2a24: adc r8b, 0
    r8 = t143;

    // 0x1422e2a32: mov rbx, qword ptr [rbp - 0x80]
    rbx = v3591;

    // 0x1422e2a36: mov r14, qword ptr [rbp - 0x78]
    r14 = v3785;

    // 0x1422e2a43: sbb r8b, al
    r8 = t144;

    // 0x1422e2a50: and rax, rdi
    rax = t145;

    // 0x1422e2a53: sub rax, qword ptr [rbp - 0x108]
    rax = v6172;

    // 0x1422e2a5a: movzx ecx, r8b
    rcx = t146;

    // 0x1422e2a5e: shl rcx, 0x3e
    rcx = t147;

    // 0x1422e2a62: add rax, rcx
    rax = t148;

    // 0x1422e2a65: sub rax, rsi
    rax = v6198;

    // 0x1422e2a68: sub rax, r10
    rax = t149;

    // 0x1422e2a6b: sub rax, r9
    rax = t150;

    // 0x1422e2a6e: sub r11, r9
    r11 = t151;

    // 0x1422e2a76: add rdx, rax
    rdx = v5854;

    // 0x1422e2a79: sub r11, rax
    r11 = v6230;

    // 0x1422e2a81: add r11, rdx
    r11 = v6242;

    // 0x1422e2a88: mov rax, qword ptr [rbp - 0x58]
    rax = v4187;

    // 0x1422e2a8c: mov rcx, qword ptr [rbp - 0x48]
    rcx = v3086;

    // 0x1422e2ab0: add r9, rcx
    r9 = v6283;

    // 0x1422e2ab3: mov r13, r10
    r13 = v6297;

    // 0x1422e2ab6: sub r13, rcx
    r13 = t152;

    // 0x1422e2ab9: mov r8, qword ptr [rbp - 0x10]
    r8 = v2805;

    // 0x1422e2abd: mov eax, r8d
    rax = t153;

    // 0x1422e2ac0: and eax, 0x5acc7eb
    rax = t154;

    // 0x1422e2ac5: add eax, eax
    rax = t155;

    // 0x1422e2acc: lea edx, [r8 + rcx]
    rdx = t156;

    // 0x1422e2ad6: and edx, r15d
    rdx = t157;

    // 0x1422e2ad9: neg eax
    rax = t158;

    // 0x1422e2adb: lea r14d, [r8 + rax]
    r14 = t159;

    // 0x1422e2adf: add r14d, 0xdacc7eb
    r14 = t160;

    // 0x1422e2ae6: and r14d, r15d
    r14 = t161;

    // 0x1422e2ae9: mov r11, r8
    r11 = v6319;

    // 0x1422e2aec: shr r11, 0x1c
    r11 = t162;

    // 0x1422e2af0: mov rsi, r8
    rsi = v6319;

    // 0x1422e2af3: mov rax, r8
    rax = v6319;

    // 0x1422e2af6: shr rsi, 0x1b
    rsi = t163;

    // 0x1422e2afa: and esi, 0x2599807
    rsi = t164;

    // 0x1422e2b04: setb dil
    rdi = t165;

    // 0x1422e2b0d: seta cl
    rcx = t166;

    // 0x1422e2b10: add r11d, edi
    r11 = t167;

    // 0x1422e2b18: lea ebx, [r11 + rdx]
    rbx = t168;

    // 0x1422e2b1c: mov edx, ebx
    rdx = t168;

    // 0x1422e2b1e: sub ebx, esi
    rbx = t169;

    // 0x1422e2b20: sub ebx, ecx
    rbx = t170;

    // 0x1422e2b22: mov r8d, ebx
    r8 = t170;

    // 0x1422e2b25: shl rbx, 0x1c
    rbx = t171;

    // 0x1422e2b29: or r14, rbx
    r14 = t172;

    // 0x1422e2b2c: and edx, r15d
    rdx = t173;

    // 0x1422e2b2f: and r8d, r15d
    r8 = t174;

    // 0x1422e2b32: mov rbx, rax
    rbx = v6396;

    // 0x1422e2b35: mov r15, rax
    r15 = v6396;

    // 0x1422e2b38: shr r15, 0x38
    r15 = t175;

    // 0x1422e2b3c: shr rbx, 0x37
    rbx = t176;

    // 0x1422e2b40: and bl, 0xf3
    rbx = t177;

    // 0x1422e2b43: mov rax, qword ptr [rbp - 0x18]
    rax = v3689;

    // 0x1422e2b5d: sete r11b
    r11 = t178;

    // 0x1422e2b61: and dil, r11b
    rdi = t179;

    // 0x1422e2b6b: setb r11b
    r11 = t180;

    // 0x1422e2b6f: or r11b, dil
    r11 = t181;

    // 0x1422e2b75: seta dl
    rdx = t182;

    // 0x1422e2b78: add esi, ecx
    rsi = t183;

    // 0x1422e2b7a: sete al
    rax = t184;

    // 0x1422e2b7d: and cl, al
    rcx = t185;

    // 0x1422e2b7f: or cl, dl
    rcx = t186;

    // 0x1422e2b81: add cl, bl
    rcx = t187;

    // 0x1422e2b83: add r11b, r15b
    r11 = t188;

    // 0x1422e2b89: mul cl
    rax = t189;

    // 0x1422e2b8b: add r11b, al
    r11 = t190;

    // 0x1422e2b8e: add r11b, 0x79
    r11 = t191;

    // 0x1422e2b92: movzx eax, r11b
    rax = t192;

    // 0x1422e2b96: shl rax, 0x38
    rax = t193;

    // 0x1422e2ba4: and r14, rcx
    r14 = t194;

    // 0x1422e2ba7: or r14, rax
    r14 = t195;

    // 0x1422e2baa: lea rax, [r14 + r13]
    rax = t196;

    // 0x1422e2bae: imul rax, qword ptr [rbp - 0x98]
    rax = v6696;

    // 0x1422e2bb6: add r9, rax
    r9 = t197;

    // 0x1422e2bb9: add r13, qword ptr [rbp - 0xf8]
    r13 = t198;

    // 0x1422e2bc0: sub r13, rax
    r13 = t199;

    // 0x1422e2bc3: sub r10, rax
    r10 = t200;

    // 0x1422e2bc6: mov rbx, qword ptr [rbp - 0x50]
    rbx = v5253;

    // 0x1422e2bca: mov r11, rbx
    r11 = v6734;

    // 0x1422e2bcd: or r11, qword ptr [rbp - 0x70]
    r11 = t201;

    // 0x1422e2bd1: mov rax, r13
    rax = v6718;

    // 0x1422e2bd4: imul rax, r11
    rax = t202;

    // 0x1422e2bd8: add r9, rax
    r9 = t203;

    // 0x1422e2bdb: sub r10, rax
    r10 = t204;

    // 0x1422e2bde: sub r13, rax
    r13 = t205;

    // 0x1422e2be1: mov r15, qword ptr [rbp - 0x28]
    r15 = v5306;

    // 0x1422e2be9: add r9, r10
    r9 = v6751;

    // 0x1422e2bec: sub r13, r10
    r13 = v6767;

    // 0x1422e2bef: mov rdx, qword ptr [rbp - 0x20]
    rdx = v5650;

    // 0x1422e2bf7: add r13, r9
    r13 = v6781;

    // 0x1422e2bfa: mov rcx, qword ptr [rbp - 0x110]
    rcx = v4582;

    // 0x1422e2c08: mov r9, qword ptr [rbp - 0x18]
    r9 = v3689;

    // 0x1422e2c11: or r15, rdx
    r15 = v6797;

    // 0x1422e2c14: or r15, r11
    r15 = v6738;

    // 0x1422e2c37: or rcx, r15
    rcx = v6833;

    // 0x1422e2c3e: mov rax, qword ptr [rbp - 0x60]
    rax = v2993;

    // 0x1422e2c42: sub rax, r14
    rax = t206;

    // 0x1422e2c45: imul rax, rcx
    rax = t207;

    // 0x1422e2c49: add rax, r14
    rax = t208;

    // 0x1422e2c50: mov rax, qword ptr [rbp - 0x68]
    rax = v3006;

    // 0x1422e2c54: mov rdx, qword ptr [rbp - 0x10]
    rdx = v2805;

    // 0x1422e2c58: sub rax, rdx
    rax = t209;

    // 0x1422e2c5b: imul rax, rcx
    rax = t210;

    // 0x1422e2c5f: add rax, rdx
    rax = t211;

    // 0x1422e2c70: imul rax, rcx
    rax = t212;

    // 0x1422e2c7e: lea r10, [rax + rcx]
    r10 = t213;

    // 0x1422e2c82: inc r10
    r10 = t214;

    // 0x1422e2c85: mov r8, qword ptr [rbp - 0x130]
    r8 = v4170;

    // 0x1422e2c9c: mov rsi, qword ptr [rbp - 0x128]
    rsi = v3650;

    // 0x1422e2ca9: mov rdi, qword ptr [rbp - 0xa0]
    rdi = v4398;

    // 0x1422e2cb9: mov rdx, qword ptr [rbp - 0x30]
    rdx = v2854;

    // 0x1422e2cbd: mov rax, qword ptr [rbp - 0x40]
    rax = v3357;

    // 0x1422e2cc7: mov rax, r9
    rax = v6820;

    // 0x1422e2ccd: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v3970;

    // 0x1422e2cd7: or rcx, r8
    rcx = v7061;

    // 0x1422e2cda: mov r8b, byte ptr [rbp - 1]
    r8 = t90;

    // 0x1422e2cde: and r8b, byte ptr [rbp - 2]
    r8 = t215;

    // 0x1422e2ce2: and r8b, byte ptr [rbp - 0x38]
    r8 = t216;

    // 0x1422e2ce6: movzx r8d, r8b
    r8 = t217;

    // 0x1422e2cfa: or rcx, rbx
    rcx = t218;

    // 0x1422e2cfd: or rcx, rdi
    rcx = v7138;

    // 0x1422e2d07: mov rax, rcx
    rax = v7145;

    // 0x1422e2d0a: or rax, r8
    rax = v7163;

    // 0x1422e2d17: imul rcx, rax
    rcx = t219;

    // 0x1422e2d25: mul rdx
    rax = t220;
    rdx = t221;

    // 0x1422e2d28: add rdx, rcx
    rdx = t222;

    // 0x1422e2d2b: imul r10, qword ptr [rbp - 0x100]
    r10 = t223;

    // 0x1422e2d41: add rax, rcx
    rax = t224;

    // 0x1422e2d4e: adc rcx, rdx
    rcx = t225;

    // 0x1422e2d51: mov rdx, qword ptr [rbp - 0x150]
    rdx = v3034;

    // 0x1422e2d5c: mov rsi, qword ptr [rbp - 0x158]
    rsi = v3021;

    // 0x1422e2d6e: mov r9, rdx
    r9 = v7241;

    // 0x1422e2d71: add r9, rsi
    r9 = v7236;

    // 0x1422e2d74: add r9, rcx
    r9 = v7230;

    // 0x1422e2d77: mov rax, qword ptr [rbp - 0xa8]
    rax = v3192;

    // 0x1422e2d7e: mov r12, rax
    r12 = v7274;

    // 0x1422e2da3: or rsi, rdx
    rsi = v7314;

    // 0x1422e2def: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v5672;

    // 0x1422e2df6: mov r10, qword ptr [rbp - 0x90]
    r10 = v2673;

    // 0x1422e2e00: mov rcx, qword ptr [rbp - 0x80]
    rcx = v6262;

    // 0x1422e2e0c: mov rcx, qword ptr [rbp - 0x60]
    rcx = v6917;

    // 0x1422e2e14: mov rcx, qword ptr [rbp - 0x68]
    rcx = v6952;

    // 0x1422e2e1f: mov rcx, qword ptr [rbp - 0x38]
    rcx = v7193;

    // 0x1422e2e2a: mov rcx, qword ptr [rbp - 0x30]
    rcx = v7240;

    // 0x1422e2e52: or rsi, rax
    rsi = v7588;

    // 0x1422e2e55: or r11, qword ptr [rbp - 0x88]
    r11 = v6738;

    // 0x1422e2e5c: mov rdx, qword ptr [rbp - 0x160]
    rdx = v3047;

    // 0x1422e2e63: sub rdx, rsi
    rdx = v7609;

    // 0x1422e2e66: imul r11, rdx
    r11 = t226;

    // 0x1422e2e74: mov r9, qword ptr [rbp - 0x18]
    r9 = v3689;

    // 0x1422e2e7b: sub rax, rsi
    rax = v7627;

    // 0x1422e2e7e: sub rax, r11
    rax = t227;

    // 0x1422e2e8b: add rcx, rax
    rcx = t228;

    // 0x1422e2e8e: lea rax, [r11 + rsi]
    rax = v7619;

    // 0x1422e2e92: sub rdx, r11
    rdx = t229;

    // 0x1422e2e9a: add rax, rcx
    rax = v7660;

    // 0x1422e2e9d: sub rdx, rcx
    rdx = v7662;

    // 0x1422e2ea5: add rdx, rax
    rdx = v7674;

    // 0x1422e2eaf: mov r8, qword ptr [rbp - 0x58]
    r8 = v4187;

    // 0x1422e2eb3: mov rax, r8
    rax = v7713;

    // 0x1422e2eb6: mov rsi, qword ptr [rbp - 0x170]
    rsi = v3060;

    // 0x1422e2ecf: add rcx, rsi
    rcx = v7717;

    // 0x1422e2eee: add rdx, rsi
    rdx = v7745;

    // 0x1422e2ef1: mov rdi, qword ptr [rbp - 0x98]
    rdi = v5737;

    // 0x1422e2efc: add rcx, rdx
    rcx = v7759;

    // 0x1422e2eff: sub rsi, rdx
    rsi = v7745;

    // 0x1422e2f06: add rsi, rcx
    rsi = v7763;

    // 0x1422e2f10: mov rax, r8
    rax = v7713;

    // 0x1422e2f13: mov rsi, qword ptr [rbp - 0x180]
    rsi = v3073;

    // 0x1422e2f2c: add rcx, rsi
    rcx = v7804;

    // 0x1422e2f2f: mov rdx, qword ptr [rbp - 0xe8]
    rdx = v3151;

    // 0x1422e2f36: sub rdx, rsi
    rdx = t230;

    // 0x1422e2f47: add rdx, rsi
    rdx = v7826;

    // 0x1422e2f4a: imul rdx, rdi
    rdx = v7840;

    // 0x1422e2f4e: add rcx, rdx
    rcx = t231;

    // 0x1422e2f51: sub rsi, rdx
    rsi = t232;

    // 0x1422e2f54: imul rsi, r15
    rsi = t233;

    // 0x1422e2f58: add rsi, rcx
    rsi = t234;

    // 0x1422e2f5b: mov rdi, r10
    rdi = v7469;

    // 0x1422e2f72: mov r10, r9
    r10 = v7625;

    // 0x1422e2f75: mov rdx, qword ptr [rbp - 0x178]
    rdx = v3099;

    // 0x1422e2f7c: sub rdx, rax
    rdx = t235;

    // 0x1422e2f89: add rcx, rdx
    rcx = t236;

    // 0x1422e2f99: mov rsi, qword ptr [rbp - 0x48]
    rsi = v6885;

    // 0x1422e2f9d: imul rcx, rsi
    rcx = t237;

    // 0x1422e2fa1: add rdx, rcx
    rdx = t238;

    // 0x1422e2fab: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v3112;

    // 0x1422e2fb2: mov rax, qword ptr [rbp - 0xf8]
    rax = v2818;

    // 0x1422e2fb9: sub rcx, rax
    rcx = t239;

    // 0x1422e2fbc: imul rcx, rsi
    rcx = t240;

    // 0x1422e2fc0: add rcx, rax
    rcx = t241;

    // 0x1422e2fca: mov rbx, qword ptr [rbp - 0x188]
    rbx = v3125;

    // 0x1422e2fd1: mov r9, rbx
    r9 = v7994;

    // 0x1422e2fd4: mov r15, r8
    r15 = v7713;

    // 0x1422e2fe5: mov rax, r9
    rax = v8000;

    // 0x1422e2feb: mov rcx, rax
    rcx = v8008;

    // 0x1422e2ffc: add rdx, rax
    rdx = v8017;

    // 0x1422e2fff: mov r12, qword ptr [rbp - 0x190]
    r12 = v3138;

    // 0x1422e3006: mov rdi, r12
    rdi = v8029;

    // 0x1422e3011: add rsi, rdx
    rsi = v8021;

    // 0x1422e3014: add rcx, rbx
    rcx = v7994;

    // 0x1422e301a: mov r13, qword ptr [rbp - 0xa0]
    r13 = v7019;

    // 0x1422e3021: or r13, qword ptr [rbp - 0x40]
    r13 = v7113;

    // 0x1422e303d: mov rax, r9
    rax = v8000;

    // 0x1422e3043: mov r9, rax
    r9 = v8084;

    // 0x1422e3046: add rdx, r8
    rdx = v8076;

    // 0x1422e304d: add rdi, rdx
    rdi = v8091;

    // 0x1422e305d: mov rdx, r9
    rdx = v8089;

    // 0x1422e3060: sub rdx, rbx
    rdx = v8120;

    // 0x1422e3063: mov r8, rdi
    r8 = v8103;

    // 0x1422e3066: sbb r8, r12
    r8 = v8130;

    // 0x1422e3069: add rdx, rax
    rdx = v8113;

    // 0x1422e3076: adc rax, r8
    rax = v8148;

    // 0x1422e3097: imul r8, r13
    r8 = v8160;

    // 0x1422e309b: add rcx, r8
    rcx = v8182;

    // 0x1422e30a1: mov r13, qword ptr [rbp - 0x50]
    r13 = v5253;

    // 0x1422e30a5: or r14, r13
    r14 = t242;

    // 0x1422e30ae: mov r8, rdi
    r8 = v8219;

    // 0x1422e30b1: imul r8, r14
    r8 = t243;

    // 0x1422e30b5: imul r14, r9
    r14 = t244;

    // 0x1422e30b9: add rcx, r14
    rcx = t245;

    // 0x1422e30bc: adc rsi, r8
    rsi = t246;

    // 0x1422e30c9: mov rax, rbx
    rax = v7994;

    // 0x1422e30dd: add rdx, r11
    rdx = v8257;

    // 0x1422e30e0: mov r11, r12
    r11 = v8029;

    // 0x1422e30e7: add r11, rdx
    r11 = v8268;

    // 0x1422e30ea: add rax, r9
    rax = v8211;

    // 0x1422e30ed: adc r11, rdi
    r11 = v8219;

    // 0x1422e30f0: sub rax, r14
    rax = t247;

    // 0x1422e30f3: sbb r11, r8
    r11 = t248;

    // 0x1422e30f6: mov rdx, qword ptr [rbp - 0x10]
    rdx = v7095;

    // 0x1422e3102: add rax, rcx
    rax = v8237;

    // 0x1422e3105: adc r11, rsi
    r11 = t249;

    // 0x1422e3108: mov r10, qword ptr [rbp - 0x90]
    r10 = v2673;

    // 0x1422e310f: mov rcx, qword ptr [rbp - 0xb8]
    rcx = v7975;

    // 0x1422e3139: mov rcx, qword ptr [rbp - 0x1a0]
    rcx = v3218;

    // 0x1422e3150: mov r8, qword ptr [rbp - 0xe8]
    r8 = v3151;

    // 0x1422e3157: lea rcx, [rdx + r8]
    rcx = t250;

    // 0x1422e315b: mov rdi, rcx
    rdi = v8416;

    // 0x1422e3162: mov r9, qword ptr [rbp - 0xc8]
    r9 = v3393;

    // 0x1422e3169: add r9, rdx
    r9 = v8406;

    // 0x1422e316c: sub r9, rdi
    r9 = v8426;

    // 0x1422e316f: imul r9, qword ptr [rbp - 0x98]
    r9 = v8434;

    // 0x1422e3177: sub rcx, rdi
    rcx = v8416;

    // 0x1422e317a: sub rcx, r9
    rcx = t251;

    // 0x1422e3187: imul rsi, r8
    rsi = t252;

    // 0x1422e318b: add rsi, rdx
    rsi = t253;

    // 0x1422e319c: sub rsi, rdi
    rsi = v8468;

    // 0x1422e319f: sub rdx, rdi
    rdx = v8476;

    // 0x1422e31a2: add rax, rdi
    rax = v8484;

    // 0x1422e31a5: mov rdi, rcx
    rdi = v8454;

    // 0x1422e31a8: imul rdi, qword ptr [rbp - 0x70]
    rdi = v8516;

    // 0x1422e31ad: sub rsi, rdi
    rsi = t254;

    // 0x1422e31b0: sub rsi, r9
    rsi = t255;

    // 0x1422e31b3: sub rdx, rdi
    rdx = t256;

    // 0x1422e31b6: sub rdx, r9
    rdx = t257;

    // 0x1422e31bc: sub rcx, rdi
    rcx = t258;

    // 0x1422e31bf: add rax, rdi
    rax = t259;

    // 0x1422e31c2: imul rsi, r13
    rsi = t260;

    // 0x1422e31c6: sub rdx, rsi
    rdx = t261;

    // 0x1422e31c9: sub rcx, rsi
    rcx = t262;

    // 0x1422e31cc: add rax, rsi
    rax = t263;

    // 0x1422e31d4: sub rcx, rdx
    rcx = v8590;

    // 0x1422e31d7: add rax, rdx
    rax = v8598;

    // 0x1422e31e4: add rsi, rax
    rsi = t264;

    // 0x1422e31ec: add rsi, rcx
    rsi = v8628;

    // 0x1422e31f9: mov r13, qword ptr [rbp - 0x1a8]
    r13 = v3177;

    // 0x1422e3200: mov rcx, r13
    rcx = v8650;

    // 0x1422e3211: mov rax, r13
    rax = v8650;

    // 0x1422e3217: mov r10, rax
    r10 = v8662;

    // 0x1422e321a: add rdx, rcx
    rdx = v8654;

    // 0x1422e321d: mov r12, qword ptr [rbp - 0x1b0]
    r12 = v3164;

    // 0x1422e3228: add rbx, rdx
    rbx = v8669;

    // 0x1422e322b: mov rax, qword ptr [rbp - 0xb0]
    rax = v7145;

    // 0x1422e3232: mov rdi, rax
    rdi = v8691;

    // 0x1422e3238: mov r9, rax
    r9 = v8695;

    // 0x1422e323b: mov rcx, rdx
    rcx = v8696;

    // 0x1422e3242: add rcx, rdi
    rcx = v8704;

    // 0x1422e324f: mov r14, rcx
    r14 = v8708;

    // 0x1422e3267: mov r8, rax
    r8 = v8730;

    // 0x1422e326a: mov rdi, rdx
    rdi = v8731;

    // 0x1422e326d: add rdi, r15
    rdi = v8726;

    // 0x1422e3270: add rdi, r14
    rdi = v8720;

    // 0x1422e3273: add r8, r10
    r8 = v8667;

    // 0x1422e3283: mov rax, r13
    rax = v8650;

    // 0x1422e3289: mov r10, rax
    r10 = v8775;

    // 0x1422e329a: add rdx, rax
    rdx = v8784;

    // 0x1422e329d: mov rax, r12
    rax = v8677;

    // 0x1422e32a4: add rax, rdx
    rax = v8788;

    // 0x1422e32a7: mov rbx, rax
    rbx = v8802;

    // 0x1422e32bc: mov rax, r9
    rax = v8700;

    // 0x1422e32c2: add rdx, r11
    rdx = v8818;

    // 0x1422e32c5: add rdx, rcx
    rdx = v8814;

    // 0x1422e32c8: add rax, r10
    rax = v8780;

    // 0x1422e32ce: mov rcx, qword ptr [rbp - 0x10]
    rcx = v7095;

    // 0x1422e32da: add rax, r8
    rax = v8755;

    // 0x1422e32e0: mov r12, qword ptr [rbp - 0x90]
    r12 = v2673;

    // 0x1422e32ff: mov rdx, qword ptr [rbp - 0x198]
    rdx = v3919;

    // 0x1422e3306: mov rcx, qword ptr [rbp - 0x148]
    rcx = v5104;

    // 0x1422e330d: sub rcx, rdx
    rcx = t265;

    // 0x1422e331a: add rax, rcx
    rax = t266;

    // 0x1422e331d: mov r9, qword ptr [rbp - 0x50]
    r9 = v5253;

    // 0x1422e3321: imul rax, r9
    rax = t267;

    // 0x1422e3325: mov rcx, qword ptr [rbp - 0x140]
    rcx = v5541;

    // 0x1422e332c: sub rcx, rdx
    rcx = t268;

    // 0x1422e332f: sub rcx, rax
    rcx = t269;

    // 0x1422e3332: mov rsi, rcx
    rsi = v8960;

    // 0x1422e333f: add rcx, rsi
    rcx = t270;

    // 0x1422e3349: add rdx, rax
    rdx = t271;

    // 0x1422e3356: add rax, rdx
    rax = t272;

    // 0x1422e3359: mov r11, qword ptr [rbp - 0x20]
    r11 = v5650;

    // 0x1422e3361: add rax, rcx
    rax = v8998;

    // 0x1422e3376: mov rcx, qword ptr [rbp - 0x58]
    rcx = v4187;

    // 0x1422e3396: add rcx, rdx
    rcx = v9045;

    // 0x1422e3399: imul rcx, qword ptr [rbp - 0xe0]
    rcx = v9047;

    // 0x1422e33b9: sub rdx, rsi
    rdx = v9059;

    // 0x1422e33c9: imul rdi, qword ptr [rbp - 0x70]
    rdi = v9091;

    // 0x1422e33de: imul r8, r9
    r8 = t273;

    // 0x1422e33e2: sub rdx, r8
    rdx = t274;

    // 0x1422e33ef: add r9, rdx
    r9 = t275;

    // 0x1422e33f7: sub rdx, r9
    rdx = v9125;

    // 0x1422e3404: add r10, rdx
    r10 = t276;

    // 0x1422e340b: add rax, qword ptr [rbp - 0x1b8]
    rax = v2831;

    // 0x1422e3415: add rax, rsi
    rax = v9177;

    // 0x1422e341b: add rax, r8
    rax = t277;

    // 0x1422e341e: add rax, r9
    rax = v9201;

    // 0x1422e3421: add rax, r10
    rax = v9209;

    // 0x1422e342e: add rcx, rax
    rcx = t278;

    // 0x1422e3431: add rcx, qword ptr [rbp - 0xd0]
    rcx = t279;

    // 0x1422e343f: pop rbp
    rbp = v2057;

    // 0x1403dc83f: mov rsp, r12
    rsp = v8887;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7482;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v6803;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = 0x600000000400;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v7506;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v7519;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7694;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7783;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v7872;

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
    rbx = v7940;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8350;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = t280;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v8640;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x1403dc84f: call qword ptr [rsp + 8]
    rsp = 0x7fff001feff8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t281;
    *(uint8_t*)0x7fff001fee4e = t282;
    *(uint8_t*)0x7fff001fee4d = t283;
    *(uint8_t*)0x7fff001fee4c = t284;
    *(uint8_t*)0x7fff001fee4b = t285;
    *(uint8_t*)0x7fff001fee4a = t286;
    *(uint8_t*)0x7fff001fee49 = t287;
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
    *(uint8_t*)0x7fff001fee77 = t288;
    *(uint8_t*)0x7fff001fee76 = t289;
    *(uint8_t*)0x7fff001fee75 = t290;
    *(uint8_t*)0x7fff001fee74 = t291;
    *(uint8_t*)0x7fff001fee73 = t292;
    *(uint8_t*)0x7fff001fee72 = t293;
    *(uint8_t*)0x7fff001fee71 = t294;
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
    *(uint8_t*)0x7fff001fee97 = t295;
    *(uint8_t*)0x7fff001fee96 = t296;
    *(uint8_t*)0x7fff001fee95 = t297;
    *(uint8_t*)0x7fff001fee94 = t298;
    *(uint8_t*)0x7fff001fee93 = t299;
    *(uint8_t*)0x7fff001fee92 = t300;
    *(uint8_t*)0x7fff001fee91 = t301;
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
    *(uint8_t*)0x7fff001feecf = t302;
    *(uint8_t*)0x7fff001feece = t303;
    *(uint8_t*)0x7fff001feecd = t304;
    *(uint8_t*)0x7fff001feecc = t305;
    *(uint8_t*)0x7fff001feecb = t306;
    *(uint8_t*)0x7fff001feeca = t307;
    *(uint8_t*)0x7fff001feec9 = t308;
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
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t309;
    *(uint8_t*)0x7fff001fee26 = t310;
    *(uint8_t*)0x7fff001fee25 = t311;
    *(uint8_t*)0x7fff001fee24 = t312;
    *(uint8_t*)0x7fff001fee23 = t313;
    *(uint8_t*)0x7fff001fee22 = t314;
    *(uint8_t*)0x7fff001fee21 = t315;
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
    *(uint128_t*)0x7fff001fef18 = 0x0;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t316;
    *(uint8_t*)0x7fff001fef2e = t317;
    *(uint8_t*)0x7fff001fef2d = t318;
    *(uint8_t*)0x7fff001fef2c = t319;
    *(uint8_t*)0x7fff001fef2b = t320;
    *(uint8_t*)0x7fff001fef2a = t321;
    *(uint8_t*)0x7fff001fef29 = t322;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t323;
    *(uint8_t*)0x7fff001fef3e = t324;
    *(uint8_t*)0x7fff001fef3d = t325;
    *(uint8_t*)0x7fff001fef3c = t326;
    *(uint8_t*)0x7fff001fef3b = t327;
    *(uint8_t*)0x7fff001fef3a = t328;
    *(uint8_t*)0x7fff001fef39 = t329;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t330;
    *(uint8_t*)0x7fff001fef46 = t331;
    *(uint8_t*)0x7fff001fef45 = t332;
    *(uint8_t*)0x7fff001fef44 = t333;
    *(uint8_t*)0x7fff001fef43 = t334;
    *(uint8_t*)0x7fff001fef42 = t335;
    *(uint8_t*)0x7fff001fef41 = t336;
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
    *(uint8_t*)0x7fff001fef67 = t337;
    *(uint8_t*)0x7fff001fef66 = t338;
    *(uint8_t*)0x7fff001fef65 = t339;
    *(uint8_t*)0x7fff001fef64 = t340;
    *(uint8_t*)0x7fff001fef63 = t341;
    *(uint8_t*)0x7fff001fef62 = t342;
    *(uint8_t*)0x7fff001fef61 = t343;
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
    *(uint8_t*)0x7fff001fef97 = t344;
    *(uint8_t*)0x7fff001fef96 = t345;
    *(uint8_t*)0x7fff001fef95 = t346;
    *(uint8_t*)0x7fff001fef94 = t347;
    *(uint8_t*)0x7fff001fef93 = t348;
    *(uint8_t*)0x7fff001fef92 = t349;
    *(uint8_t*)0x7fff001fef91 = t350;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t351;
    *(uint8_t*)0x7fff001fef9e = t352;
    *(uint8_t*)0x7fff001fef9d = t353;
    *(uint8_t*)0x7fff001fef9c = t354;
    *(uint8_t*)0x7fff001fef9b = t355;
    *(uint8_t*)0x7fff001fef9a = t356;
    *(uint8_t*)0x7fff001fef99 = t357;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t358;
    *(uint8_t*)0x7fff001fefb6 = t359;
    *(uint8_t*)0x7fff001fefb5 = t360;
    *(uint8_t*)0x7fff001fefb4 = t361;
    *(uint8_t*)0x7fff001fefb3 = t362;
    *(uint8_t*)0x7fff001fefb2 = t363;
    *(uint8_t*)0x7fff001fefb1 = t364;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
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

    // 0x1403af101: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x140216cce: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x140216cdf: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1422e1f4f: push rbp
    *(uint8_t*)0x7fff001fee37 = t337;
    *(uint8_t*)0x7fff001fee36 = t338;
    *(uint8_t*)0x7fff001fee35 = t339;
    *(uint8_t*)0x7fff001fee34 = t340;
    *(uint8_t*)0x7fff001fee33 = t341;
    *(uint8_t*)0x7fff001fee32 = t342;
    *(uint8_t*)0x7fff001fee31 = t343;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1422e1f5e: mov qword ptr [rbp - 0xf0], rax
    *(uint8_t*)0x7fff001fed47 = 0xe9;
    *(uint8_t*)0x7fff001fed46 = 0xc2;
    *(uint8_t*)0x7fff001fed45 = 0x8e;
    *(uint8_t*)0x7fff001fed44 = 0xe9;
    *(uint8_t*)0x7fff001fed43 = 0x75;
    *(uint8_t*)0x7fff001fed42 = 0xd3;
    *(uint8_t*)0x7fff001fed41 = 0x1e;
    *(uint64_t*)0x7fff001fed40 = v2792;

    // 0x1422e1f6a: mov qword ptr [rbp - 0x10], rax
    *(uint8_t*)0x7fff001fee27 = t365;
    *(uint8_t*)0x7fff001fee26 = t366;
    *(uint8_t*)0x7fff001fee25 = t367;
    *(uint8_t*)0x7fff001fee24 = t368;
    *(uint8_t*)0x7fff001fee23 = t369;
    *(uint8_t*)0x7fff001fee22 = t370;
    *(uint8_t*)0x7fff001fee21 = t371;
    *(uint64_t*)0x7fff001fee20 = v2805;

    // 0x1422e1f73: mov qword ptr [rbp - 0xf8], rax
    *(uint8_t*)0x7fff001fed3f = t372;
    *(uint8_t*)0x7fff001fed3e = t373;
    *(uint8_t*)0x7fff001fed3d = t374;
    *(uint8_t*)0x7fff001fed3c = t375;
    *(uint8_t*)0x7fff001fed3b = t376;
    *(uint8_t*)0x7fff001fed3a = t377;
    *(uint8_t*)0x7fff001fed39 = t378;
    *(uint64_t*)0x7fff001fed38 = v2818;

    // 0x1422e1f96: cmp r10, rax
    *(bytes<0>*)<sym> = 0xf95327b4164b87f0;

    // 0x1422e1fac: cmp r10, rax
    *(bytes<0>*)<sym> = 0x69025022ce3d49f8;

    // 0x1422e1fbd: cmp r10, rax
    *(bytes<0>*)<sym> = 0x69025022ce3d49f7;

    // 0x1422e1fd5: cmp r10, rax
    *(bytes<0>*)<sym> = 0x2396f7043feb5046;

    // 0x1422e201c: mov qword ptr [rbp - 0x90], r12
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xee;
    *(uint64_t*)0x7fff001feda0 = v2673;

    // 0x1422e2028: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = t379;
    *(uint8_t*)0x7fff001fedd6 = t380;
    *(uint8_t*)0x7fff001fedd5 = t381;
    *(uint8_t*)0x7fff001fedd4 = t382;
    *(uint8_t*)0x7fff001fedd3 = t383;
    *(uint8_t*)0x7fff001fedd2 = t384;
    *(uint8_t*)0x7fff001fedd1 = t385;
    *(uint64_t*)0x7fff001fedd0 = v2993;

    // 0x1422e2034: mov qword ptr [rbp - 0x68], rcx
    *(uint8_t*)0x7fff001fedcf = t386;
    *(uint8_t*)0x7fff001fedce = t387;
    *(uint8_t*)0x7fff001fedcd = t388;
    *(uint8_t*)0x7fff001fedcc = t389;
    *(uint8_t*)0x7fff001fedcb = t390;
    *(uint8_t*)0x7fff001fedca = t391;
    *(uint8_t*)0x7fff001fedc9 = t392;
    *(uint64_t*)0x7fff001fedc8 = v3006;

    // 0x1422e2048: mov qword ptr [rbp - 0x158], rcx
    *(uint8_t*)0x7fff001fecdf = 0x0;
    *(uint8_t*)0x7fff001fecde = 0x0;
    *(uint8_t*)0x7fff001fecdd = 0x0;
    *(uint8_t*)0x7fff001fecdc = 0x0;
    *(uint8_t*)0x7fff001fecdb = 0x0;
    *(uint8_t*)0x7fff001fecda = 0x0;
    *(uint8_t*)0x7fff001fecd9 = 0x0;
    *(uint64_t*)0x7fff001fecd8 = v3021;

    // 0x1422e2057: mov qword ptr [rbp - 0x150], rcx
    *(uint8_t*)0x7fff001fece7 = 0x0;
    *(uint8_t*)0x7fff001fece6 = 0x0;
    *(uint8_t*)0x7fff001fece5 = 0x0;
    *(uint8_t*)0x7fff001fece4 = 0x0;
    *(uint8_t*)0x7fff001fece3 = 0x0;
    *(uint8_t*)0x7fff001fece2 = 0x0;
    *(uint8_t*)0x7fff001fece1 = 0x0;
    *(uint64_t*)0x7fff001fece0 = v3034;

    // 0x1422e2066: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = t393;
    *(uint8_t*)0x7fff001fecd6 = t394;
    *(uint8_t*)0x7fff001fecd5 = t395;
    *(uint8_t*)0x7fff001fecd4 = t396;
    *(uint8_t*)0x7fff001fecd3 = t397;
    *(uint8_t*)0x7fff001fecd2 = t398;
    *(uint8_t*)0x7fff001fecd1 = t399;
    *(uint64_t*)0x7fff001fecd0 = v3047;

    // 0x1422e2075: mov qword ptr [rbp - 0x170], rcx
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v3060;

    // 0x1422e2084: mov qword ptr [rbp - 0x180], rcx
    *(uint8_t*)0x7fff001fecb7 = t400;
    *(uint8_t*)0x7fff001fecb6 = t401;
    *(uint8_t*)0x7fff001fecb5 = t402;
    *(uint8_t*)0x7fff001fecb4 = t403;
    *(uint8_t*)0x7fff001fecb3 = t404;
    *(uint8_t*)0x7fff001fecb2 = t405;
    *(uint8_t*)0x7fff001fecb1 = t406;
    *(uint64_t*)0x7fff001fecb0 = v3073;

    // 0x1422e2093: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t407;
    *(uint8_t*)0x7fff001fedee = t408;
    *(uint8_t*)0x7fff001feded = t409;
    *(uint8_t*)0x7fff001fedec = t410;
    *(uint8_t*)0x7fff001fedeb = t411;
    *(uint8_t*)0x7fff001fedea = t412;
    *(uint8_t*)0x7fff001fede9 = t413;
    *(uint64_t*)0x7fff001fede8 = v3086;

    // 0x1422e209f: mov qword ptr [rbp - 0x178], r11
    *(uint8_t*)0x7fff001fecbf = t414;
    *(uint8_t*)0x7fff001fecbe = t415;
    *(uint8_t*)0x7fff001fecbd = t416;
    *(uint8_t*)0x7fff001fecbc = t417;
    *(uint8_t*)0x7fff001fecbb = t418;
    *(uint8_t*)0x7fff001fecba = t419;
    *(uint8_t*)0x7fff001fecb9 = t420;
    *(uint64_t*)0x7fff001fecb8 = v3099;

    // 0x1422e20ae: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t421;
    *(uint8_t*)0x7fff001fed7e = t422;
    *(uint8_t*)0x7fff001fed7d = t423;
    *(uint8_t*)0x7fff001fed7c = t424;
    *(uint8_t*)0x7fff001fed7b = t425;
    *(uint8_t*)0x7fff001fed7a = t426;
    *(uint8_t*)0x7fff001fed79 = t427;
    *(uint64_t*)0x7fff001fed78 = v3112;

    // 0x1422e20bd: mov qword ptr [rbp - 0x188], rcx
    *(uint8_t*)0x7fff001fecaf = 0x0;
    *(uint8_t*)0x7fff001fecae = 0x0;
    *(uint8_t*)0x7fff001fecad = 0x0;
    *(uint8_t*)0x7fff001fecac = 0x0;
    *(uint8_t*)0x7fff001fecab = 0x0;
    *(uint8_t*)0x7fff001fecaa = 0x0;
    *(uint8_t*)0x7fff001feca9 = 0x0;
    *(uint64_t*)0x7fff001feca8 = v3125;

    // 0x1422e20cc: mov qword ptr [rbp - 0x190], rcx
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x0;
    *(uint8_t*)0x7fff001feca4 = 0x0;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x0;
    *(uint8_t*)0x7fff001feca1 = 0x0;
    *(uint64_t*)0x7fff001feca0 = v3138;

    // 0x1422e20db: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = t428;
    *(uint8_t*)0x7fff001fed4e = t429;
    *(uint8_t*)0x7fff001fed4d = t430;
    *(uint8_t*)0x7fff001fed4c = t431;
    *(uint8_t*)0x7fff001fed4b = t432;
    *(uint8_t*)0x7fff001fed4a = t433;
    *(uint8_t*)0x7fff001fed49 = t434;
    *(uint64_t*)0x7fff001fed48 = v3151;

    // 0x1422e20ea: mov qword ptr [rbp - 0x1b0], rcx
    *(uint8_t*)0x7fff001fec87 = 0x0;
    *(uint8_t*)0x7fff001fec86 = 0x0;
    *(uint8_t*)0x7fff001fec85 = 0x0;
    *(uint8_t*)0x7fff001fec84 = 0x0;
    *(uint8_t*)0x7fff001fec83 = 0x0;
    *(uint8_t*)0x7fff001fec82 = 0x0;
    *(uint8_t*)0x7fff001fec81 = 0x0;
    *(uint64_t*)0x7fff001fec80 = v3164;

    // 0x1422e20f9: mov qword ptr [rbp - 0x1a8], rcx
    *(uint8_t*)0x7fff001fec8f = 0x0;
    *(uint8_t*)0x7fff001fec8e = 0x0;
    *(uint8_t*)0x7fff001fec8d = 0x0;
    *(uint8_t*)0x7fff001fec8c = 0x0;
    *(uint8_t*)0x7fff001fec8b = 0x0;
    *(uint8_t*)0x7fff001fec8a = 0x0;
    *(uint8_t*)0x7fff001fec89 = 0x0;
    *(uint64_t*)0x7fff001fec88 = v3177;

    // 0x1422e210e: mov qword ptr [rbp - 0xa8], rax
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v3192;

    // 0x1422e212b: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0xff;
    *(uint8_t*)0x7fff001fec96 = 0xff;
    *(uint8_t*)0x7fff001fec95 = 0x80;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0xff;
    *(uint8_t*)0x7fff001fec92 = 0xe0;
    *(uint8_t*)0x7fff001fec91 = 0x10;
    *(uint64_t*)0x7fff001fec90 = v3218;

    // 0x1422e2148: mov qword ptr [rbp - 0x1b8], rdi
    *(uint8_t*)0x7fff001fec7f = 0x0;
    *(uint8_t*)0x7fff001fec7e = 0x0;
    *(uint8_t*)0x7fff001fec7d = 0x0;
    *(uint8_t*)0x7fff001fec7c = 0x1;
    *(uint8_t*)0x7fff001fec7b = 0x40;
    *(uint8_t*)0x7fff001fec7a = 0x0;
    *(uint8_t*)0x7fff001fec79 = 0x3d;
    *(uint64_t*)0x7fff001fec78 = v2831;

    // 0x1422e21ac: mov qword ptr [rbp - 0xc8], rdi
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v3393;

    // 0x1422e21c0: mov qword ptr [rbp - 0x100], r9
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x7f;
    *(uint8_t*)0x7fff001fed34 = 0xff;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x1f;
    *(uint8_t*)0x7fff001fed31 = 0xf0;
    *(uint64_t*)0x7fff001fed30 = v3216;

    // 0x1422e2223: mov qword ptr [rbp - 0x40], rsi
    *(uint64_t*)0x7fff001fedf0 = v3357;

    // 0x1422e2251: mov qword ptr [rbp - 0x30], r14
    *(uint64_t*)0x7fff001fee00 = v2854;

    // 0x1422e2258: mov qword ptr [rbp - 0x80], r15
    *(uint64_t*)0x7fff001fedb0 = v3591;

    // 0x1422e230a: mov qword ptr [rbp - 0x78], r9
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3785;

    // 0x1422e2373: mov qword ptr [rbp - 0x198], r10
    *(uint8_t*)0x7fff001fec9f = 0xdd;
    *(uint8_t*)0x7fff001fec9e = 0x7a;
    *(uint8_t*)0x7fff001fec9d = 0x6;
    *(uint8_t*)0x7fff001fec9c = 0x16;
    *(uint8_t*)0x7fff001fec9b = 0x45;
    *(uint8_t*)0x7fff001fec9a = 0xac;
    *(uint8_t*)0x7fff001fec99 = 0x32;
    *(uint64_t*)0x7fff001fec98 = v3919;

    // 0x1422e239c: mov qword ptr [rbp - 0xb0], rax
    *(uint64_t*)0x7fff001fed80 = v3970;

    // 0x1422e23ad: mov qword ptr [rbp - 0x168], r13
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x60;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x4;
    *(uint64_t*)0x7fff001fecc8 = v2962;

    // 0x1422e23eb: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v4068;

    // 0x1422e2432: cmp r9, rcx
    *(bytes<0>*)<sym> = 0x3df3d88f10acefbe;

    // 0x1422e2439: mov qword ptr [rbp - 0x130], rsi
    *(uint8_t*)0x7fff001fed07 = 0x0;
    *(uint8_t*)0x7fff001fed06 = 0x0;
    *(uint8_t*)0x7fff001fed05 = 0x0;
    *(uint8_t*)0x7fff001fed04 = 0x0;
    *(uint8_t*)0x7fff001fed03 = 0x0;
    *(uint8_t*)0x7fff001fed02 = 0x0;
    *(uint8_t*)0x7fff001fed01 = 0x0;
    *(uint64_t*)0x7fff001fed00 = v4170;

    // 0x1422e244d: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v4187;

    // 0x1422e24b7: mov qword ptr [rbp - 0x128], r15
    *(uint8_t*)0x7fff001fed0f = 0x0;
    *(uint8_t*)0x7fff001fed0e = 0x0;
    *(uint8_t*)0x7fff001fed0d = 0x0;
    *(uint8_t*)0x7fff001fed0c = 0x0;
    *(uint8_t*)0x7fff001fed0b = 0x0;
    *(uint8_t*)0x7fff001fed0a = 0x0;
    *(uint8_t*)0x7fff001fed09 = 0x0;
    *(uint64_t*)0x7fff001fed08 = v3650;

    // 0x1422e24d4: mov qword ptr [rbp - 0xe0], rax
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v4347;

    // 0x1422e24f1: mov qword ptr [rbp - 0x120], rcx
    *(uint8_t*)0x7fff001fed17 = 0xca;
    *(uint8_t*)0x7fff001fed16 = 0x58;
    *(uint8_t*)0x7fff001fed15 = 0x3f;
    *(uint8_t*)0x7fff001fed14 = 0xa1;
    *(uint8_t*)0x7fff001fed13 = 0x75;
    *(uint8_t*)0x7fff001fed12 = 0xe3;
    *(uint8_t*)0x7fff001fed11 = 0xd3;
    *(uint64_t*)0x7fff001fed10 = v4380;

    // 0x1422e24fe: mov qword ptr [rbp - 0xa0], rax
    *(uint64_t*)0x7fff001fed90 = v4398;

    // 0x1422e2541: mov qword ptr [rbp - 0x118], rax
    *(uint8_t*)0x7fff001fed1f = 0x76;
    *(uint8_t*)0x7fff001fed1e = 0xb9;
    *(uint8_t*)0x7fff001fed1d = 0x6b;
    *(uint8_t*)0x7fff001fed1c = 0xb1;
    *(uint8_t*)0x7fff001fed1b = 0x8d;
    *(uint8_t*)0x7fff001fed1a = 0xc6;
    *(uint8_t*)0x7fff001fed19 = 0xd3;
    *(uint64_t*)0x7fff001fed18 = v4473;

    // 0x1422e254c: mov byte ptr [rbp - 3], r14b
    *(uint8_t*)0x7fff001fee2d = 0x0;

    // 0x1422e259a: mov qword ptr [rbp - 0x110], rcx
    *(uint8_t*)0x7fff001fed27 = 0xf0;
    *(uint8_t*)0x7fff001fed26 = 0x84;
    *(uint8_t*)0x7fff001fed25 = 0x80;
    *(uint8_t*)0x7fff001fed24 = 0x56;
    *(uint8_t*)0x7fff001fed23 = 0xb3;
    *(uint8_t*)0x7fff001fed22 = 0x87;
    *(uint8_t*)0x7fff001fed21 = 0x22;
    *(uint64_t*)0x7fff001fed20 = v4582;

    // 0x1422e25a7: mov dword ptr [rbp - 0xbc], eax
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint32_t*)0x7fff001fed74 = 0x0;

    // 0x1422e25f5: mov qword ptr [rbp - 0xd8], rax
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint64_t*)0x7fff001fed58 = v4697;

    // 0x1422e26ea: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0xbd;
    *(uint8_t*)0x7fff001fee1e = 0x5a;
    *(uint8_t*)0x7fff001fee1d = 0x37;
    *(uint8_t*)0x7fff001fee1c = 0x57;
    *(uint8_t*)0x7fff001fee1b = 0x46;
    *(uint8_t*)0x7fff001fee1a = 0x76;
    *(uint8_t*)0x7fff001fee19 = 0xef;
    *(uint64_t*)0x7fff001fee18 = v3689;

    // 0x1422e2709: mov qword ptr [rbp - 0x70], r8
    *(uint8_t*)0x7fff001fedc7 = 0x0;
    *(uint8_t*)0x7fff001fedc6 = 0x0;
    *(uint8_t*)0x7fff001fedc5 = 0x0;
    *(uint8_t*)0x7fff001fedc4 = 0x0;
    *(uint8_t*)0x7fff001fedc3 = 0x0;
    *(uint8_t*)0x7fff001fedc2 = 0x0;
    *(uint8_t*)0x7fff001fedc1 = 0x0;
    *(uint64_t*)0x7fff001fedc0 = v5020;

    // 0x1422e274a: mov qword ptr [rbp - 0x148], r9
    *(uint8_t*)0x7fff001fecef = t435;
    *(uint8_t*)0x7fff001fecee = t436;
    *(uint8_t*)0x7fff001feced = t437;
    *(uint8_t*)0x7fff001fecec = t438;
    *(uint8_t*)0x7fff001feceb = t439;
    *(uint8_t*)0x7fff001fecea = t440;
    *(uint8_t*)0x7fff001fece9 = t441;
    *(uint64_t*)0x7fff001fece8 = v5104;

    // 0x1422e27bf: and r11d, edi
    *(bytes<0>*)<sym> = t442;

    // 0x1422e27c2: mov qword ptr [rbp - 0x50], r11
    *(uint8_t*)0x7fff001fede7 = t443;
    *(uint8_t*)0x7fff001fede6 = t444;
    *(uint8_t*)0x7fff001fede5 = t445;
    *(uint8_t*)0x7fff001fede4 = t446;
    *(uint8_t*)0x7fff001fede3 = t447;
    *(uint8_t*)0x7fff001fede2 = t448;
    *(uint8_t*)0x7fff001fede1 = t449;
    *(uint64_t*)0x7fff001fede0 = v5253;

    // 0x1422e27eb: mov qword ptr [rbp - 0x28], rax
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v5306;

    // 0x1422e2800: cmp rdx, rax
    *(bytes<0>*)<sym> = t450;

    // 0x1422e2840: cmp r8, rax
    *(bytes<0>*)<sym> = t451;

    // 0x1422e2847: mov byte ptr [rbp - 2], r13b
    *(uint8_t*)0x7fff001fee2e = t452;
    *(uint8_t*)0x7fff001fee2e = t452;

    // 0x1422e2884: cmp r8, rax
    *(bytes<0>*)<sym> = t453;

    // 0x1422e288b: mov byte ptr [rbp - 1], dil
    *(uint8_t*)0x7fff001fee2f = t454;
    *(uint8_t*)0x7fff001fee2f = t454;

    // 0x1422e28bb: mov qword ptr [rbp - 0x140], r8
    *(uint8_t*)0x7fff001fecf7 = t455;
    *(uint8_t*)0x7fff001fecf6 = t456;
    *(uint8_t*)0x7fff001fecf5 = t457;
    *(uint8_t*)0x7fff001fecf4 = t458;
    *(uint8_t*)0x7fff001fecf3 = t459;
    *(uint8_t*)0x7fff001fecf2 = t460;
    *(uint8_t*)0x7fff001fecf1 = t461;
    *(uint64_t*)0x7fff001fecf0 = v5541;

    // 0x1422e28f5: mov eax, r13d
    *(bytes<0>*)<sym> = t462;

    // 0x1422e28fe: movzx eax, al
    *(bytes<0>*)<sym> = t463;
    *(bytes<0>*)<sym> = t464;

    // 0x1422e2904: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v5650;

    // 0x1422e290f: mov qword ptr [rbp - 0xd0], rdx
    *(uint8_t*)0x7fff001fed67 = t465;
    *(uint8_t*)0x7fff001fed66 = t466;
    *(uint8_t*)0x7fff001fed65 = t467;
    *(uint8_t*)0x7fff001fed64 = t468;
    *(uint8_t*)0x7fff001fed63 = t469;
    *(uint8_t*)0x7fff001fed62 = t470;
    *(uint8_t*)0x7fff001fed61 = t471;
    *(uint64_t*)0x7fff001fed60 = v5672;

    // 0x1422e294e: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v5737;

    // 0x1422e2969: mov qword ptr [rbp - 0x108], rdx
    *(uint8_t*)0x7fff001fed2f = 0x0;
    *(uint8_t*)0x7fff001fed2e = 0x0;
    *(uint8_t*)0x7fff001fed2d = 0x0;
    *(uint8_t*)0x7fff001fed2c = 0x0;
    *(uint8_t*)0x7fff001fed2b = 0x0;
    *(uint8_t*)0x7fff001fed2a = 0x0;
    *(uint8_t*)0x7fff001fed29 = 0x0;
    *(uint64_t*)0x7fff001fed28 = v5755;

    // 0x1422e2998: mov r8d, r15d
    *(bytes<0>*)<sym> = t472;

    // 0x1422e299b: and r8d, ebx
    *(bytes<0>*)<sym> = t473;

    // 0x1422e29a4: mov eax, r15d
    *(bytes<0>*)<sym> = t472;

    // 0x1422e29a7: and eax, r12d
    *(bytes<0>*)<sym> = t474;

    // 0x1422e29aa: add eax, eax
    *(bytes<0>*)<sym> = t475;

    // 0x1422e29ac: add r12d, r15d
    *(bytes<0>*)<sym> = t476;

    // 0x1422e29af: and r12d, ebx
    *(bytes<0>*)<sym> = t477;

    // 0x1422e29b2: neg eax
    *(bytes<0>*)<sym> = t478;

    // 0x1422e29b4: lea edi, [r15 + rax]
    *(bytes<0>*)<sym> = t479;

    // 0x1422e29b8: add edi, 0x23a5dd26
    *(bytes<0>*)<sym> = t480;

    // 0x1422e29be: and edi, ebx
    *(bytes<0>*)<sym> = t481;

    // 0x1422e29c7: mov r13d, r14d
    *(bytes<0>*)<sym> = t482;

    // 0x1422e29ca: and r13d, ebx
    *(bytes<0>*)<sym> = t483;

    // 0x1422e29d4: and eax, 0x3f6e27e6
    *(bytes<0>*)<sym> = t484;

    // 0x1422e29db: cmp edi, r12d
    *(bytes<0>*)<sym> = t485;

    // 0x1422e29e1: cmp r12d, r8d
    *(bytes<0>*)<sym> = t486;

    // 0x1422e29e4: adc r14d, 0x5fb713f3
    *(bytes<0>*)<sym> = t487;

    // 0x1422e29ee: sub r8d, eax
    *(bytes<0>*)<sym> = t488;

    // 0x1422e29f1: sub r8d, ecx
    *(bytes<0>*)<sym> = t489;

    // 0x1422e29fe: and r12d, ebx
    *(bytes<0>*)<sym> = t490;

    // 0x1422e2a01: and r14d, ebx
    *(bytes<0>*)<sym> = t491;

    // 0x1422e2a0b: or eax, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x1422e2a0d: neg eax
    *(bytes<0>*)<sym> = t493;

    // 0x1422e2a0f: test eax, 0x7fffffff
    *(bytes<0>*)<sym> = t494;

    // 0x1422e2a19: cmp r12d, r14d
    *(bytes<0>*)<sym> = t495;

    // 0x1422e2a21: cmp r14d, r13d
    *(bytes<0>*)<sym> = t496;

    // 0x1422e2a3a: mov qword ptr [rcx + rbx], r14
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x0;
    *(uint8_t*)0x7fff001ff00b = 0x0;
    *(uint8_t*)0x7fff001ff00a = 0x0;
    *(uint8_t*)0x7fff001ff009 = 0x0;
    *(uint64_t*)0x7fff001ff008 = v6147;

    // 0x1422e2a5a: movzx ecx, r8b
    *(bytes<0>*)<sym> = t497;
    *(bytes<0>*)<sym> = t498;

    // 0x1422e2a84: mov qword ptr [rbp - 0x80], r11
    *(uint8_t*)0x7fff001fedb7 = t499;
    *(uint8_t*)0x7fff001fedb6 = t500;
    *(uint8_t*)0x7fff001fedb5 = t501;
    *(uint8_t*)0x7fff001fedb4 = t502;
    *(uint8_t*)0x7fff001fedb3 = t503;
    *(uint8_t*)0x7fff001fedb2 = t504;
    *(uint8_t*)0x7fff001fedb1 = t505;
    *(uint64_t*)0x7fff001fedb0 = v6262;

    // 0x1422e2abd: mov eax, r8d
    *(bytes<0>*)<sym> = t506;

    // 0x1422e2ac0: and eax, 0x5acc7eb
    *(bytes<0>*)<sym> = t507;

    // 0x1422e2ac5: add eax, eax
    *(bytes<0>*)<sym> = t508;

    // 0x1422e2acc: lea edx, [r8 + rcx]
    *(bytes<0>*)<sym> = t509;

    // 0x1422e2ad6: and edx, r15d
    *(bytes<0>*)<sym> = t510;

    // 0x1422e2ad9: neg eax
    *(bytes<0>*)<sym> = t511;

    // 0x1422e2adb: lea r14d, [r8 + rax]
    *(bytes<0>*)<sym> = t512;

    // 0x1422e2adf: add r14d, 0xdacc7eb
    *(bytes<0>*)<sym> = t513;

    // 0x1422e2ae6: and r14d, r15d
    *(bytes<0>*)<sym> = t514;

    // 0x1422e2afa: and esi, 0x2599807
    *(bytes<0>*)<sym> = t515;

    // 0x1422e2b02: cmp edx, ecx
    *(bytes<0>*)<sym> = t516;

    // 0x1422e2b0a: cmp r14d, edx
    *(bytes<0>*)<sym> = t517;

    // 0x1422e2b10: add r11d, edi
    *(bytes<0>*)<sym> = t518;

    // 0x1422e2b18: lea ebx, [r11 + rdx]
    *(bytes<0>*)<sym> = t519;

    // 0x1422e2b1e: sub ebx, esi
    *(bytes<0>*)<sym> = t520;

    // 0x1422e2b20: sub ebx, ecx
    *(bytes<0>*)<sym> = t521;

    // 0x1422e2b2c: and edx, r15d
    *(bytes<0>*)<sym> = t522;

    // 0x1422e2b2f: and r8d, r15d
    *(bytes<0>*)<sym> = t523;

    // 0x1422e2b56: test r11d, 0xfffffff
    *(bytes<0>*)<sym> = t524;

    // 0x1422e2b69: cmp edx, eax
    *(bytes<0>*)<sym> = t525;

    // 0x1422e2b72: cmp r8d, edx
    *(bytes<0>*)<sym> = t526;

    // 0x1422e2b78: add esi, ecx
    *(bytes<0>*)<sym> = t527;

    // 0x1422e2b92: movzx eax, r11b
    *(bytes<0>*)<sym> = t528;
    *(bytes<0>*)<sym> = t529;

    // 0x1422e2c30: mov qword ptr [rbp - 0x88], rcx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v6872;

    // 0x1422e2c3a: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = t530;
    *(uint8_t*)0x7fff001fedee = t531;
    *(uint8_t*)0x7fff001feded = t532;
    *(uint8_t*)0x7fff001fedec = t533;
    *(uint8_t*)0x7fff001fedeb = t534;
    *(uint8_t*)0x7fff001fedea = t535;
    *(uint8_t*)0x7fff001fede9 = t536;
    *(uint64_t*)0x7fff001fede8 = v6885;

    // 0x1422e2c4c: mov qword ptr [rbp - 0x60], rax
    *(uint8_t*)0x7fff001fedd7 = t537;
    *(uint8_t*)0x7fff001fedd6 = t538;
    *(uint8_t*)0x7fff001fedd5 = t539;
    *(uint8_t*)0x7fff001fedd4 = t540;
    *(uint8_t*)0x7fff001fedd3 = t541;
    *(uint8_t*)0x7fff001fedd2 = t542;
    *(uint8_t*)0x7fff001fedd1 = t543;
    *(uint64_t*)0x7fff001fedd0 = v6917;

    // 0x1422e2c62: mov qword ptr [rbp - 0x68], rax
    *(uint8_t*)0x7fff001fedcf = t544;
    *(uint8_t*)0x7fff001fedce = t545;
    *(uint8_t*)0x7fff001fedcd = t546;
    *(uint8_t*)0x7fff001fedcc = t547;
    *(uint8_t*)0x7fff001fedcb = t548;
    *(uint8_t*)0x7fff001fedca = t549;
    *(uint8_t*)0x7fff001fedc9 = t550;
    *(uint64_t*)0x7fff001fedc8 = v6952;

    // 0x1422e2cb2: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v7019;

    // 0x1422e2ce6: movzx r8d, r8b
    *(bytes<0>*)<sym> = t551;
    *(bytes<0>*)<sym> = t552;

    // 0x1422e2ced: mov qword ptr [rbp - 0x10], r8
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v7095;

    // 0x1422e2cf3: mov qword ptr [rbp - 0x40], rsi
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v7113;

    // 0x1422e2d00: mov qword ptr [rbp - 0xb0], rcx
    *(uint8_t*)0x7fff001fed87 = t553;
    *(uint8_t*)0x7fff001fed86 = t554;
    *(uint8_t*)0x7fff001fed85 = t555;
    *(uint8_t*)0x7fff001fed84 = t556;
    *(uint8_t*)0x7fff001fed83 = t557;
    *(uint8_t*)0x7fff001fed82 = t558;
    *(uint8_t*)0x7fff001fed81 = t559;
    *(uint64_t*)0x7fff001fed80 = v7145;

    // 0x1422e2d33: mov qword ptr [rbp - 0x38], r10
    *(uint8_t*)0x7fff001fedff = t560;
    *(uint8_t*)0x7fff001fedfe = t561;
    *(uint8_t*)0x7fff001fedfd = t562;
    *(uint8_t*)0x7fff001fedfc = t563;
    *(uint8_t*)0x7fff001fedfb = t564;
    *(uint8_t*)0x7fff001fedfa = t565;
    *(uint8_t*)0x7fff001fedf9 = t566;
    *(uint64_t*)0x7fff001fedf8 = v7193;

    // 0x1422e2d6a: mov qword ptr [rbp - 0x30], rax
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v7240;

    // 0x1422e2dc3: cmp edx, eax
    *(bytes<0>*)<sym> = 0xf0000001;

    // 0x1422e2dd7: test edi, 0xfffffff
    *(bytes<0>*)<sym> = 0xfffff;

    // 0x1422e2de2: cmp r8d, edx
    *(bytes<0>*)<sym> = 0xfff00001;

    // 0x1422e2ded: cmp edx, ebx
    *(bytes<0>*)<sym> = 0xfffff;

    // 0x1422e2dfd: mov qword ptr [r10], rcx
    *(uint8_t*)0x7fff001fee47 = t567;
    *(uint8_t*)0x7fff001fee46 = t568;
    *(uint8_t*)0x7fff001fee45 = t569;
    *(uint8_t*)0x7fff001fee44 = t570;
    *(uint8_t*)0x7fff001fee43 = t571;
    *(uint8_t*)0x7fff001fee42 = t572;
    *(uint8_t*)0x7fff001fee41 = t573;
    *(uint64_t*)0x7fff001fee40 = v7467;

    // 0x1422e2e04: mov qword ptr [r10 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = t574;
    *(uint8_t*)0x7fff001fee4e = t575;
    *(uint8_t*)0x7fff001fee4d = t576;
    *(uint8_t*)0x7fff001fee4c = t577;
    *(uint8_t*)0x7fff001fee4b = t578;
    *(uint8_t*)0x7fff001fee4a = t579;
    *(uint8_t*)0x7fff001fee49 = t580;
    *(uint64_t*)0x7fff001fee48 = v7482;

    // 0x1422e2e08: mov qword ptr [r10 + 0x30], r13
    *(uint8_t*)0x7fff001fee77 = t581;
    *(uint8_t*)0x7fff001fee76 = t582;
    *(uint8_t*)0x7fff001fee75 = t583;
    *(uint8_t*)0x7fff001fee74 = t584;
    *(uint8_t*)0x7fff001fee73 = t585;
    *(uint8_t*)0x7fff001fee72 = t586;
    *(uint8_t*)0x7fff001fee71 = t587;
    *(uint64_t*)0x7fff001fee70 = v6803;

    // 0x1422e2e10: mov qword ptr [r10 + 0x50], rcx
    *(uint8_t*)0x7fff001fee97 = t588;
    *(uint8_t*)0x7fff001fee96 = t589;
    *(uint8_t*)0x7fff001fee95 = t590;
    *(uint8_t*)0x7fff001fee94 = t591;
    *(uint8_t*)0x7fff001fee93 = t592;
    *(uint8_t*)0x7fff001fee92 = t593;
    *(uint8_t*)0x7fff001fee91 = t594;
    *(uint64_t*)0x7fff001fee90 = v7506;

    // 0x1422e2e18: mov qword ptr [r10 + 0x88], rcx
    *(uint8_t*)0x7fff001feecf = t595;
    *(uint8_t*)0x7fff001feece = t596;
    *(uint8_t*)0x7fff001feecd = t597;
    *(uint8_t*)0x7fff001feecc = t598;
    *(uint8_t*)0x7fff001feecb = t599;
    *(uint8_t*)0x7fff001feeca = t600;
    *(uint8_t*)0x7fff001feec9 = t601;
    *(uint64_t*)0x7fff001feec8 = v7519;

    // 0x1422e2e23: mov qword ptr [r10 + 0xa8], rcx
    *(uint8_t*)0x7fff001feeef = t602;
    *(uint8_t*)0x7fff001feeee = t603;
    *(uint8_t*)0x7fff001feeed = t604;
    *(uint8_t*)0x7fff001feeec = t605;
    *(uint8_t*)0x7fff001feeeb = t606;
    *(uint8_t*)0x7fff001feeea = t607;
    *(uint8_t*)0x7fff001feee9 = t608;
    *(uint64_t*)0x7fff001feee8 = v7532;

    // 0x1422e2e2e: mov qword ptr [r10 + 0xd8], rcx
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x0;
    *(uint8_t*)0x7fff001fef1b = 0x0;
    *(uint8_t*)0x7fff001fef1a = 0x0;
    *(uint8_t*)0x7fff001fef19 = 0x0;
    *(uint64_t*)0x7fff001fef18 = v7545;

    // 0x1422e2e35: mov qword ptr [r10 + 0xe0], r9
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint64_t*)0x7fff001fef20 = v7266;

    // 0x1422e2ea8: mov qword ptr [r10 + 0xe8], rdx
    *(uint8_t*)0x7fff001fef2f = t609;
    *(uint8_t*)0x7fff001fef2e = t610;
    *(uint8_t*)0x7fff001fef2d = t611;
    *(uint8_t*)0x7fff001fef2c = t612;
    *(uint8_t*)0x7fff001fef2b = t613;
    *(uint8_t*)0x7fff001fef2a = t614;
    *(uint8_t*)0x7fff001fef29 = t615;
    *(uint64_t*)0x7fff001fef28 = v7694;

    // 0x1422e2f09: mov qword ptr [r10 + 0xf0], rsi
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7783;

    // 0x1422e2f5e: mov qword ptr [r10 + 0x100], rsi
    *(uint8_t*)0x7fff001fef47 = t616;
    *(uint8_t*)0x7fff001fef46 = t617;
    *(uint8_t*)0x7fff001fef45 = t618;
    *(uint8_t*)0x7fff001fef44 = t619;
    *(uint8_t*)0x7fff001fef43 = t620;
    *(uint8_t*)0x7fff001fef42 = t621;
    *(uint8_t*)0x7fff001fef41 = t622;
    *(uint64_t*)0x7fff001fef40 = v7872;

    // 0x1422e2fa4: mov qword ptr [rdi + 0x150], rdx
    *(uint8_t*)0x7fff001fef97 = t623;
    *(uint8_t*)0x7fff001fef96 = t624;
    *(uint8_t*)0x7fff001fef95 = t625;
    *(uint8_t*)0x7fff001fef94 = t626;
    *(uint8_t*)0x7fff001fef93 = t627;
    *(uint8_t*)0x7fff001fef92 = t628;
    *(uint8_t*)0x7fff001fef91 = t629;
    *(uint64_t*)0x7fff001fef90 = v7940;

    // 0x1422e2fc3: mov qword ptr [rbp - 0xb8], rcx
    *(uint8_t*)0x7fff001fed7f = t630;
    *(uint8_t*)0x7fff001fed7e = t631;
    *(uint8_t*)0x7fff001fed7d = t632;
    *(uint8_t*)0x7fff001fed7c = t633;
    *(uint8_t*)0x7fff001fed7b = t634;
    *(uint8_t*)0x7fff001fed7a = t635;
    *(uint8_t*)0x7fff001fed79 = t636;
    *(uint64_t*)0x7fff001fed78 = v7975;

    // 0x1422e3116: mov qword ptr [r10 + 0x158], rcx
    *(uint8_t*)0x7fff001fef9f = t637;
    *(uint8_t*)0x7fff001fef9e = t638;
    *(uint8_t*)0x7fff001fef9d = t639;
    *(uint8_t*)0x7fff001fef9c = t640;
    *(uint8_t*)0x7fff001fef9b = t641;
    *(uint8_t*)0x7fff001fef9a = t642;
    *(uint8_t*)0x7fff001fef99 = t643;
    *(uint64_t*)0x7fff001fef98 = v8350;

    // 0x1422e311d: mov qword ptr [r10 + 0x160], rax
    *(uint8_t*)0x7fff001fefa7 = t644;
    *(uint8_t*)0x7fff001fefa6 = t645;
    *(uint8_t*)0x7fff001fefa5 = t646;
    *(uint8_t*)0x7fff001fefa4 = t647;
    *(uint8_t*)0x7fff001fefa3 = t648;
    *(uint8_t*)0x7fff001fefa2 = t649;
    *(uint8_t*)0x7fff001fefa1 = t650;
    *(uint64_t*)0x7fff001fefa0 = v8332;

    // 0x1422e3124: mov qword ptr [r10 + 0x168], r11
    *(uint8_t*)0x7fff001fefaf = t651;
    *(uint8_t*)0x7fff001fefae = t652;
    *(uint8_t*)0x7fff001fefad = t653;
    *(uint8_t*)0x7fff001fefac = t654;
    *(uint8_t*)0x7fff001fefab = t655;
    *(uint8_t*)0x7fff001fefaa = t656;
    *(uint8_t*)0x7fff001fefa9 = t657;
    *(uint64_t*)0x7fff001fefa8 = v8340;

    // 0x1422e32e7: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = t658;
    *(uint8_t*)0x7fff001fefb6 = t659;
    *(uint8_t*)0x7fff001fefb5 = t660;
    *(uint8_t*)0x7fff001fefb4 = t661;
    *(uint8_t*)0x7fff001fefb3 = t662;
    *(uint8_t*)0x7fff001fefb2 = t663;
    *(uint8_t*)0x7fff001fefb1 = t664;
    *(uint64_t*)0x7fff001fefb0 = v8640;

    // 0x1422e32ef: mov qword ptr [r12 + 0x178], rax
    *(uint8_t*)0x7fff001fefbf = 0x0;
    *(uint8_t*)0x7fff001fefbe = 0x0;
    *(uint8_t*)0x7fff001fefbd = 0x0;
    *(uint8_t*)0x7fff001fefbc = 0x0;
    *(uint8_t*)0x7fff001fefbb = 0x0;
    *(uint8_t*)0x7fff001fefba = 0x0;
    *(uint8_t*)0x7fff001fefb9 = 0x0;
    *(uint64_t*)0x7fff001fefb8 = v8871;

    // 0x1422e32f7: mov qword ptr [r12 + 0x180], rdx
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
    *(uint64_t*)0x7fff001fefc0 = v8879;

    // 0x1422e3364: mov qword ptr [r12 + 0x198], rax
    *(uint8_t*)0x7fff001fefdf = t665;
    *(uint8_t*)0x7fff001fefde = t666;
    *(uint8_t*)0x7fff001fefdd = t667;
    *(uint8_t*)0x7fff001fefdc = t668;
    *(uint8_t*)0x7fff001fefdb = t669;
    *(uint8_t*)0x7fff001fefda = t670;
    *(uint8_t*)0x7fff001fefd9 = t671;
    *(uint64_t*)0x7fff001fefd8 = v9012;

    // 0x1403dc842: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x3d;
    *(uint8_t*)0x7fff001fee39 = 0xc8;
    *(uint64_t*)0x7fff001fee38 = 0x1403dc847;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    *(bytes<0>*)<sym> = t672;

    // 0x1403dc84f: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x3d;
    *(uint8_t*)0x7fff001feff9 = 0xc8;
    *(uint64_t*)0x7fff001feff8 = 0x1403dc853;

    // 0x14f2: add byte ptr [rax], al
    *(uint8_t*)0x0 = 0x0;
```
