# Devirtualized pseudocode — chain driver_1403d6059

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1403d6059` |
| seed | `0x5d36cbbb3f30a32c` |
| insns_emulated | `3446` |
| expected_insns | `999` |
| halt_reason | `wall_timeout_60s` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd2586a` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 987 |
| raw mem_writes | 5805 |
| stmts after lifting | 2180 |
| constant-only writes before fold | 1272 |
| constant-only writes after fold  | 1272 |
| byte-stores coalesced | 106 |
| stmts killed by DCE | 649 |
| CSE duplicate RHS avoided | 60 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.62 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd2586c
```

## CSE common sub-expressions

```
    t1 = (v2865 + v2857)
    t2 = (v2867 - v2792)
    t3 = (v3817 ^ v3815)
    t4 = (v3821 * v3815)
    t5 = (v3832 >> 0x3c)
    t6 = (v3841 >> 0x20)
    t7 = (v3843 >> (zext<64>(extract<7:0>(v3834)) & 0x3f))
    t8 = (v3859 ^ v3857)
    t9 = (v3861 * v3857)
   t10 = (v3872 >> 0x3c)
   t11 = (v3881 >> 0x20)
   t12 = (v3883 >> (zext<64>(extract<7:0>(v3874)) & 0x3f))
   t13 = (v3850 ^ v3828)
   t14 = (v3897 * v3815)
   t15 = (v3890 ^ v3868)
   t16 = (v3908 * v3857)
   t17 = (v3915 ^ v3904)
   t18 = (v3926 ^ v3919)
   t19 = (v3937 ^ v3935)
   t20 = (v3939 * v3935)
   t21 = (v3950 >> 0x3c)
   t22 = (v3959 >> 0x20)
   t23 = (v3961 >> (zext<64>(extract<7:0>(v3952)) & 0x3f))
   t24 = (v3968 ^ v3946)
   t25 = (v3975 * v3935)
   t26 = (v3982 ^ v3904)
   t27 = (v3993 ^ v3986)
   t28 = (v3995 | v3928)
   t29 = concat(0x0, ((v4045 == 1) ? 0x1 : 0x0))
   t30 = (v4051 ^ v4049)
   t31 = (v4064 * v4049)
   t32 = (v4075 >> 0x3c)
   t33 = (v4084 >> 0x20)
   t34 = (v4086 >> (zext<64>(extract<7:0>(v4077)) & 0x3f))
   t35 = (v4093 ^ v4071)
   t36 = (v4100 * v4049)
   t37 = (v4107 ^ v3904)
   t38 = concat(0x0, ((v4133 == 1) ? 0x1 : 0x0))
   t39 = (v4161 ^ v4159)
   t40 = (v4163 * v4159)
   t41 = (v4174 >> 0x3c)
   t42 = (v4183 >> 0x20)
   t43 = (v4185 >> (zext<64>(extract<7:0>(v4176)) & 0x3f))
   t44 = (v4192 ^ v4170)
   t45 = (v4199 * v4159)
   t46 = (v4206 ^ v3904)
   t47 = (v4257 + v4236)
   t48 = (v5690 ^ v5686)
   t49 = (v5692 * v5686)
   t50 = (v5703 >> 0x3c)
   t51 = (v5712 >> 0x20)
   t52 = (v5714 >> (zext<64>(extract<7:0>(v5705)) & 0x3f))
   t53 = (v5721 ^ v5699)
   t54 = (v5738 * v5686)
   t55 = (v5751 ^ v5749)
   t56 = (v5753 * v5749)
   t57 = (v5764 >> 0x3c)
   t58 = (v5773 >> 0x20)
   t59 = (v5775 >> (zext<64>(extract<7:0>(v5766)) & 0x3f))
   t60 = (v5782 ^ v5760)
   t61 = (v5789 * v5749)
   t62 = (v5745 ^ v5796)
   t63 = (v5809 ^ v5807)
   t64 = (v5811 * v5807)
   t65 = (v5822 >> 0x3c)
   t66 = (v5831 >> 0x20)
   t67 = (v5833 >> (zext<64>(extract<7:0>(v5824)) & 0x3f))
   t68 = (v5847 ^ v5800)
   t69 = (v5840 ^ v5818)
   t70 = (v5856 * v5807)
   t71 = (v5863 ^ v5796)
   t72 = (v5874 ^ v5867)
   t73 = (v5876 | v5849)
   t74 = concat(0x0, ((v5920 == 1) ? 0x1 : 0x0))
   t75 = (v5926 ^ v5924)
   t76 = (v5928 * v5924)
   t77 = (v5939 >> 0x3c)
   t78 = (v5948 >> 0x20)
   t79 = (v5950 >> (zext<64>(extract<7:0>(v5941)) & 0x3f))
   t80 = (v5957 ^ v5935)
   t81 = (v5971 * v5924)
   t82 = (v5978 ^ v5796)
   t83 = concat(0x0, ((v6004 == 1) ? 0x1 : 0x0))
   t84 = (v6012 ^ v6010)
   t85 = (v6014 * v6010)
   t86 = (v6025 >> 0x3c)
   t87 = (v6034 >> 0x20)
   t88 = (v6036 >> (zext<64>(extract<7:0>(v6027)) & 0x3f))
   t89 = (v6043 ^ v6021)
   t90 = (v6059 * v6010)
   t91 = (v6066 ^ v5796)
   t92 = (v6109 + v6101)
   t93 = (v6399 - v6401)
   t94 = (v6403 + v6392)
   t95 = (v6419 - v6401)
   t96 = (v6443 + v6435)
   t97 = zext<?>(v6526)
   t98 = zext<?>(v6534)
   t99 = zext<?>(v6558)
  t100 = (v6573 >> 0x15)
  t101 = zext<?>(v6600)
  t102 = zext<?>(v6603)
  t103 = concat(0x0, (((~(v6620) & ~(v6624)) == 1) ? 0x1 : 0x0))
  t104 = concat(0x0, (((~(v6637) & ~(v6641)) == 1) ? 0x1 : 0x0))
  t105 = zext<?>(v6652)
  t106 = zext<?>(v6661)
  t107 = zext<?>(v6666)
  t108 = zext<?>(v6675)
  t109 = (v6676 << 0x15)
  t110 = zext<?>(v6700)
  t111 = zext<?>(v6708)
  t112 = (v6754 >> 0x2a)
  t113 = zext<?>(v6774)
  t114 = zext<?>(v6777)
  t115 = concat(0x0, (((~(v6794) & ~(v6798)) == 1) ? 0x1 : 0x0))
  t116 = zext<?>(v6811)
  t117 = concat(0x0, ((v6832 == 1) ? 0x1 : 0x0))
  t118 = zext<?>(v6836)
  t119 = zext<?>(v6839)
  t120 = zext<?>(v6847)
  t121 = concat(0x0, (((~(v6864) & ~(v6868)) == 1) ? 0x1 : 0x0))
  t122 = zext<?>(v6872)
  t123 = zext<?>(v6875)
  t124 = zext<?>(v6884)
  t125 = concat(0x0, ((v6905 == 1) ? 0x1 : 0x0))
  t126 = (v6909 & v6693)
  t127 = zext<?>(v6918)
  t128 = zext<?>(v6921)
  t129 = zext<?>(v6929)
  t130 = zext<?>(v6937)
  t131 = zext<?>(v6948)
  t132 = zext<?>(v6956)
  t133 = zext<?>(v6965)
  t134 = zext<?>(v6974)
  t135 = (v6966 << 0x2a)
  t136 = (v6911 | v6982)
  t137 = (v5688 >> 0x3f)
  t138 = zext<?>(v7012)
  t139 = concat(extract<63:8>(v7013), extract<7:0>(v7005))
  t140 = concat(extract<63:8>(v7022), (extract<7:0>(v7022) ^ extract<7:0>(v7005)))
  t141 = concat(0x0, (((v6832 == 1) ? 0x1 : 0x0) & v6808))
  t142 = concat(0x0, ((((~(v6794) & ~(v6798)) == 1) ? 0x1 : 0x0) | (((v6832 == 1) ? 0x1 : 0x0) & v6808)))
  t143 = zext<?>(v7079)
  t144 = concat(0xc422496beb1111, ((v7093 == 1) ? 0x1 : 0x0))
  t145 = concat(0xc422496beb1111, (((v7093 == 1) ? 0x1 : 0x0) & ((((~(v6794) & ~(v6798)) == 1) ? 0x1 : 0x0) | (((v6832 == 1) ? 0x1 : 0x0) & v6808))))
  t146 = concat(0xc422496beb1111, ((((v7093 == 1) ? 0x1 : 0x0) & ((((~(v6794) & ~(v6798)) == 1) ? 0x1 : 0x0) | (((v6832 == 1) ? 0x1 : 0x0) & v6808))) | (((~(v7038) & ~(v7042)) == 1) ? 0x1 : 0x0)))
  t147 = concat(0xc422496beb1111, (((((v7093 == 1) ? 0x1 : 0x0) & ((((~(v6794) & ~(v6798)) == 1) ? 0x1 : 0x0) | (((v6832 == 1) ? 0x1 : 0x0) & v6808))) | (((~(v7038) & ~(v7042)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7022) ^ extract<7:0>(v7005))))
  t148 = concat(extract<63:8>(v7154), (((~(v7120) & ~(v7124)) == 1) ? 0x1 : 0x0))
  t149 = concat(0x0, (((v6905 == 1) ? 0x1 : 0x0) & v6649))
  t150 = concat(0x0, ((((~(v6864) & ~(v6868)) == 1) ? 0x1 : 0x0) | (((v6905 == 1) ? 0x1 : 0x0) & v6649)))
  t151 = zext<?>(v7183)
  t152 = zext<?>(v7192)
  t153 = concat(0x0, ((v7206 == 1) ? 0x1 : 0x0))
  t154 = concat(0x0, (((v7206 == 1) ? 0x1 : 0x0) & ((((~(v6864) & ~(v6868)) == 1) ? 0x1 : 0x0) | (((v6905 == 1) ? 0x1 : 0x0) & v6649))))
  t155 = concat(0x0, ((((v7206 == 1) ? 0x1 : 0x0) & ((((~(v6864) & ~(v6868)) == 1) ? 0x1 : 0x0) | (((v6905 == 1) ? 0x1 : 0x0) & v6649))) | (((~(v7120) & ~(v7124)) == 1) ? 0x1 : 0x0)))
  t156 = concat(0x0, (((((v7206 == 1) ? 0x1 : 0x0) & ((((~(v6864) & ~(v6868)) == 1) ? 0x1 : 0x0) | (((v6905 == 1) ? 0x1 : 0x0) & v6649))) | (((~(v7120) & ~(v7124)) == 1) ? 0x1 : 0x0)) ^ (((((v7093 == 1) ? 0x1 : 0x0) & ((((~(v6794) & ~(v6798)) == 1) ? 0x1 : 0x0) | (((v6832 == 1) ? 0x1 : 0x0) & v6808))) | (((~(v7038) & ~(v7042)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7022) ^ extract<7:0>(v7005)))))
  t157 = zext<?>(v7232)
  t158 = (v7233 << 0x3f)
  t159 = ((extract<0:0>((v6989 >> 0x3f)) == 0) ? v6989 : (v6989 & (v6989 - 0x8000000000000000)))
  t160 = (v7243 | v7235)
  t161 = (v7252 - v7245)
  t162 = -(v7245)
  t163 = (v8041 * v8039)
  t164 = (v8047 >> 0x20)
  t165 = (v8056 >> 0x3c)
  t166 = (v8049 >> (zext<64>(extract<7:0>(v8058)) & 0x3f))
  t167 = (v8065 ^ v8043)
  t168 = (v8074 * v8039)
  t169 = (v8081 ^ v8035)
  t170 = (v8106 * v8085)
  t171 = -(v8108)
  t172 = (v8124 * v8085)
  t173 = (v8130 ^ v8035)
  t174 = (v8132 ^ v8126)
  t175 = (v8146 * v8085)
  t176 = (v8152 - v8148)
  t177 = extract<63:56>(v2048)
  t178 = extract<55:48>(v2048)
  t179 = extract<47:40>(v2048)
  t180 = extract<39:32>(v2048)
  t181 = extract<31:24>(v2048)
  t182 = extract<23:16>(v2048)
  t183 = extract<15:8>(v2048)
  t184 = extract<63:56>(v2050)
  t185 = extract<55:48>(v2050)
  t186 = extract<47:40>(v2050)
  t187 = extract<39:32>(v2050)
  t188 = extract<31:24>(v2050)
  t189 = extract<23:16>(v2050)
  t190 = extract<15:8>(v2050)
  t191 = extract<63:56>(v2054)
  t192 = extract<55:48>(v2054)
  t193 = extract<47:40>(v2054)
  t194 = extract<39:32>(v2054)
  t195 = extract<31:24>(v2054)
  t196 = extract<23:16>(v2054)
  t197 = extract<15:8>(v2054)
  t198 = extract<63:56>(v2058)
  t199 = extract<55:48>(v2058)
  t200 = extract<47:40>(v2058)
  t201 = extract<39:32>(v2058)
  t202 = extract<31:24>(v2058)
  t203 = extract<23:16>(v2058)
  t204 = extract<15:8>(v2058)
  t205 = extract<63:56>(v2056)
  t206 = extract<55:48>(v2056)
  t207 = extract<47:40>(v2056)
  t208 = extract<39:32>(v2056)
  t209 = extract<31:24>(v2056)
  t210 = extract<23:16>(v2056)
  t211 = extract<15:8>(v2056)
  t212 = extract<63:56>(v2051)
  t213 = extract<55:48>(v2051)
  t214 = extract<47:40>(v2051)
  t215 = extract<39:32>(v2051)
  t216 = extract<31:24>(v2051)
  t217 = extract<23:16>(v2051)
  t218 = extract<15:8>(v2051)
  t219 = extract<63:56>(v2053)
  t220 = extract<55:48>(v2053)
  t221 = extract<47:40>(v2053)
  t222 = extract<39:32>(v2053)
  t223 = extract<31:24>(v2053)
  t224 = extract<23:16>(v2053)
  t225 = extract<15:8>(v2053)
  t226 = extract<63:56>(v2055)
  t227 = extract<55:48>(v2055)
  t228 = extract<47:40>(v2055)
  t229 = extract<39:32>(v2055)
  t230 = extract<31:24>(v2055)
  t231 = extract<23:16>(v2055)
  t232 = extract<15:8>(v2055)
  t233 = extract<63:56>(v2057)
  t234 = extract<55:48>(v2057)
  t235 = extract<47:40>(v2057)
  t236 = extract<39:32>(v2057)
  t237 = extract<31:24>(v2057)
  t238 = extract<23:16>(v2057)
  t239 = extract<15:8>(v2057)
  t240 = extract<63:56>(v2403)
  t241 = extract<55:48>(v2403)
  t242 = extract<47:40>(v2403)
  t243 = extract<39:32>(v2403)
  t244 = extract<31:24>(v2403)
  t245 = extract<23:16>(v2403)
  t246 = extract<15:8>(v2403)
  t247 = extract<63:56>(v2059)
  t248 = extract<55:48>(v2059)
  t249 = extract<47:40>(v2059)
  t250 = extract<39:32>(v2059)
  t251 = extract<31:24>(v2059)
  t252 = extract<23:16>(v2059)
  t253 = extract<15:8>(v2059)
  t254 = extract<63:56>(v2049)
  t255 = extract<55:48>(v2049)
  t256 = extract<47:40>(v2049)
  t257 = extract<39:32>(v2049)
  t258 = extract<31:24>(v2049)
  t259 = extract<23:16>(v2049)
  t260 = extract<15:8>(v2049)
  t261 = extract<63:56>(v3819)
  t262 = extract<55:48>(v3819)
  t263 = extract<47:40>(v3819)
  t264 = extract<39:32>(v3819)
  t265 = extract<31:24>(v3819)
  t266 = extract<23:16>(v3819)
  t267 = extract<15:8>(v3819)
  t268 = (v4118 - v4125)
  t269 = extract<63:56>(v5488)
  t270 = extract<55:48>(v5488)
  t271 = extract<47:40>(v5488)
  t272 = extract<39:32>(v5488)
  t273 = extract<31:24>(v5488)
  t274 = extract<23:16>(v5488)
  t275 = extract<15:8>(v5488)
  t276 = extract<63:56>(v5501)
  t277 = extract<55:48>(v5501)
  t278 = extract<47:40>(v5501)
  t279 = extract<39:32>(v5501)
  t280 = extract<31:24>(v5501)
  t281 = extract<23:16>(v5501)
  t282 = extract<15:8>(v5501)
  t283 = extract<63:56>(v5514)
  t284 = extract<55:48>(v5514)
  t285 = extract<47:40>(v5514)
  t286 = extract<39:32>(v5514)
  t287 = extract<31:24>(v5514)
  t288 = extract<23:16>(v5514)
  t289 = extract<15:8>(v5514)
  t290 = extract<63:56>(v5529)
  t291 = extract<55:48>(v5529)
  t292 = extract<47:40>(v5529)
  t293 = extract<39:32>(v5529)
  t294 = extract<31:24>(v5529)
  t295 = extract<23:16>(v5529)
  t296 = extract<15:8>(v5529)
  t297 = (v5982 - v5989)
  t298 = extract<63:56>(v6505)
  t299 = extract<55:48>(v6505)
  t300 = extract<47:40>(v6505)
  t301 = extract<39:32>(v6505)
  t302 = extract<31:24>(v6505)
  t303 = extract<23:16>(v6505)
  t304 = extract<15:8>(v6505)
  t305 = extract<31:0>(v5688)
  t306 = (v6534 & 0x1fffff)
  t307 = extract<31:0>(v6575)
  t308 = -(v6558)
  t309 = extract<31:0>(v6643)
  t310 = (v6600 + extract<31:0>(v6626))
  t311 = extract<31:0>(v6626)
  t312 = (v6652 - v6603)
  t313 = (v6666 - extract<31:0>(v6643))
  t314 = (v6652 & 0x1fffff)
  t315 = (v6675 & 0x1fffff)
  t316 = extract<63:56>(v6756)
  t317 = extract<55:48>(v6756)
  t318 = extract<47:40>(v6756)
  t319 = extract<39:32>(v6756)
  t320 = extract<31:24>(v6756)
  t321 = extract<23:16>(v6756)
  t322 = extract<15:8>(v6756)
  t323 = extract<31:0>(v6756)
  t324 = -(v6700)
  t325 = (((~(v6620) & ~(v6624)) == 1) ? 0x1 : 0x0)
  t326 = (extract<31:0>(v6575) + v6661)
  t327 = (v6811 & 0x1fffff)
  t328 = extract<31:0>(v6834)
  t329 = (v6836 & v6661)
  t330 = (v6839 | extract<31:0>(v6800))
  t331 = (v6708 - v6700)
  t332 = (v6603 + v6872)
  t333 = -(v6875)
  t334 = (v6884 & 0x1fffff)
  t335 = extract<31:0>(v6907)
  t336 = (v6918 & v6872)
  t337 = (v6921 | extract<31:0>(v6870))
  t338 = (v6774 + v6847)
  t339 = (v6937 & 0x1fffff)
  t340 = (v6937 - v6777)
  t341 = (v6956 - v6929)
  t342 = (0x1fffff & v6965)
  t343 = extract<31:0>(v7005)
  t344 = -(v6948)
  t345 = (v6847 + extract<31:0>(v6756))
  t346 = (v7079 & 0x1fffff)
  t347 = (v6974 - v6948)
  t348 = extract<63:56>(v7154)
  t349 = extract<55:48>(v7154)
  t350 = extract<47:40>(v7154)
  t351 = extract<39:32>(v7154)
  t352 = extract<31:24>(v7154)
  t353 = extract<23:16>(v7154)
  t354 = extract<15:8>(v7154)
  t355 = (v6929 + v6777)
  t356 = -(v7183)
  t357 = (v7192 & 0x1fffff)
  t358 = (((((v7206 == 1) ? 0x1 : 0x0) & ((((~(v6864) & ~(v6868)) == 1) ? 0x1 : 0x0) | (((v6905 == 1) ? 0x1 : 0x0) & v6649))) | (((~(v7120) & ~(v7124)) == 1) ? 0x1 : 0x0)) ^ (((((v7093 == 1) ? 0x1 : 0x0) & ((((~(v6794) & ~(v6798)) == 1) ? 0x1 : 0x0) | (((v6832 == 1) ? 0x1 : 0x0) & v6808))) | (((~(v7038) & ~(v7042)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7022) ^ extract<7:0>(v7005))))
  t359 = zext<?>(v7231)
  t360 = extract<63:56>(v7332)
  t361 = extract<55:48>(v7332)
  t362 = extract<47:40>(v7332)
  t363 = extract<39:32>(v7332)
  t364 = extract<31:24>(v7332)
  t365 = extract<23:16>(v7332)
  t366 = extract<15:8>(v7332)
  t367 = extract<63:56>(v7913)
  t368 = extract<55:48>(v7913)
  t369 = extract<47:40>(v7913)
  t370 = extract<39:32>(v7913)
  t371 = extract<31:24>(v7913)
  t372 = extract<23:16>(v7913)
  t373 = extract<15:8>(v7913)
  t374 = extract<63:56>(v7921)
  t375 = extract<55:48>(v7921)
  t376 = extract<47:40>(v7921)
  t377 = extract<39:32>(v7921)
  t378 = extract<31:24>(v7921)
  t379 = extract<23:16>(v7921)
  t380 = extract<15:8>(v7921)
  t381 = extract<63:56>(v7953)
  t382 = extract<55:48>(v7953)
  t383 = extract<47:40>(v7953)
  t384 = extract<39:32>(v7953)
  t385 = extract<31:24>(v7953)
  t386 = extract<23:16>(v7953)
  t387 = extract<15:8>(v7953)
  t388 = extract<63:56>(v7951)
  t389 = extract<55:48>(v7951)
  t390 = extract<47:40>(v7951)
  t391 = extract<39:32>(v7951)
  t392 = extract<31:24>(v7951)
  t393 = extract<23:16>(v7951)
  t394 = extract<15:8>(v7951)
  t395 = extract<7:0>(v8099)
  t396 = (0x2 * extract<7:0>(v8099))
  t397 = (0x3 * extract<7:0>(v8099))
  t398 = (0x4 * extract<7:0>(v8099))
  t399 = (0x5 * extract<7:0>(v8099))
  t400 = (0x6 * extract<7:0>(v8099))
  t401 = (0x7 * extract<7:0>(v8099))
  t402 = (0x8 * extract<7:0>(v8099))
  t403 = (0x9 * extract<7:0>(v8099))
  t404 = (0xa * extract<7:0>(v8099))
  t405 = (0xb * extract<7:0>(v8099))
  t406 = (0xc * extract<7:0>(v8099))
  t407 = (0xd * extract<7:0>(v8099))
  t408 = (0xe * extract<7:0>(v8099))
  t409 = (0xf * extract<7:0>(v8099))
  t410 = (0x10 * extract<7:0>(v8099))
  t411 = (0x11 * extract<7:0>(v8099))
  t412 = (0x12 * extract<7:0>(v8099))
  t413 = (0x13 * extract<7:0>(v8099))
  t414 = (0x14 * extract<7:0>(v8099))
  t415 = (0x15 * extract<7:0>(v8099))
  t416 = (0x16 * extract<7:0>(v8099))
  t417 = (0x17 * extract<7:0>(v8099))
  t418 = (0x18 * extract<7:0>(v8099))
  t419 = (0x19 * extract<7:0>(v8099))
  t420 = (0x1a * extract<7:0>(v8099))
  t421 = (0x1b * extract<7:0>(v8099))
  t422 = (0x1c * extract<7:0>(v8099))
  t423 = (0x1d * extract<7:0>(v8099))
  t424 = (0x1e * extract<7:0>(v8099))
  t425 = (0x1f * extract<7:0>(v8099))
  t426 = (0x20 * extract<7:0>(v8099))
  t427 = (0x21 * extract<7:0>(v8099))
  t428 = (0x22 * extract<7:0>(v8099))
  t429 = (0x23 * extract<7:0>(v8099))
  t430 = (0x24 * extract<7:0>(v8099))
  t431 = (0x25 * extract<7:0>(v8099))
  t432 = (0x26 * extract<7:0>(v8099))
  t433 = (0x27 * extract<7:0>(v8099))
  t434 = (0x28 * extract<7:0>(v8099))
  t435 = (0x29 * extract<7:0>(v8099))
  t436 = (0x2a * extract<7:0>(v8099))
  t437 = (0x2b * extract<7:0>(v8099))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x14171f631: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1410f7fa8: mov rbp, rsp
    rbp = v2770;

    // 0x1410f7fb2: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2390;

    // 0x1410f7fba: mov r14, qword ptr [r12 + 0xf0]
    r14 = v2406;

    // 0x1410f7fc2: mov rdx, qword ptr [r12 + 0x198]
    rdx = v2731;

    // 0x1410f7fdb: mov r8, rax
    r8 = v2811;

    // 0x1410f800b: mov r10, r8
    r10 = v2818;

    // 0x1410f8011: mov r8, qword ptr [r12 + 0x50]
    r8 = v2054;

    // 0x1410f8016: add r8, rcx
    r8 = t1;

    // 0x1410f8019: mov r9, rsi
    r9 = v2792;

    // 0x1410f8020: sub r8, rsi
    r8 = t2;

    // 0x1410f803a: mov rsi, rdi
    rsi = v2917;

    // 0x1410f804a: sub rcx, r8
    rcx = v2931;

    // 0x1410f8054: add r10, r8
    r10 = v2951;

    // 0x1410f8057: add r10, rcx
    r10 = v2959;

    // 0x1410f8068: mov r9, r14
    r9 = v2794;

    // 0x1410f806b: xor r9, r8
    r9 = v2986;

    // 0x1410f8072: mov rcx, r9
    rcx = v2997;

    // 0x1410f8079: mov r10, r9
    r10 = v2997;

    // 0x1410f8090: mov rbx, r14
    rbx = v2794;

    // 0x1410f8093: xor rbx, r11
    rbx = v3033;

    // 0x1410f809a: mov rcx, rbx
    rcx = v3044;

    // 0x1410f80a1: mov r9, rbx
    r9 = v3044;

    // 0x1410f80c3: mov rbx, r14
    rbx = v2794;

    // 0x1410f80c6: mov r15, r14
    r15 = v2794;

    // 0x1410f80c9: xor rbx, r11
    rbx = v3095;

    // 0x1410f80d0: mov rcx, rbx
    rcx = v3108;

    // 0x1410f80d7: mov r14, rbx
    r14 = v3108;

    // 0x1410f810f: mov rbx, r15
    rbx = v3099;

    // 0x1410f8112: xor rbx, r11
    rbx = v3174;

    // 0x1410f8119: mov rcx, rbx
    rcx = v3185;

    // 0x1410f8120: mov r14, rbx
    r14 = v3185;

    // 0x1410f8153: mov r11, r15
    r11 = v3099;

    // 0x1410f8156: mov r12, r15
    r12 = v3099;

    // 0x1410f8159: xor r11, r10
    r11 = v3257;

    // 0x1410f8160: mov rcx, r11
    rcx = v3270;

    // 0x1410f8167: mov r14, r11
    r14 = v3270;

    // 0x1410f8192: mov r15, rcx
    r15 = v3331;

    // 0x1410f81a6: mov r9, r12
    r9 = v3261;

    // 0x1410f81a9: xor r9, r11
    r9 = v3351;

    // 0x1410f81b0: mov rcx, r9
    rcx = v3362;

    // 0x1410f81b7: mov r10, r9
    r10 = v3362;

    // 0x1410f81ce: mov r14, r12
    r14 = v3261;

    // 0x1410f81d1: xor r14, rbx
    r14 = v3398;

    // 0x1410f81d8: mov rcx, r14
    rcx = v3409;

    // 0x1410f81df: mov r9, r14
    r9 = v3409;

    // 0x1410f8201: mov rbx, r12
    rbx = v3261;

    // 0x1410f8204: xor rbx, r11
    rbx = v3460;

    // 0x1410f820b: mov rcx, rbx
    rcx = v3471;

    // 0x1410f8212: mov r14, rbx
    r14 = v3471;

    // 0x1410f8256: sub r10, r8
    r10 = v3560;

    // 0x1410f8278: mov r14, r12
    r14 = v3261;

    // 0x1410f827f: xor r14, rbx
    r14 = v3596;

    // 0x1410f8286: mov rcx, r14
    rcx = v3618;

    // 0x1410f828d: mov r15, r14
    r15 = v3618;

    // 0x1410f82b6: mov r13, rbx
    r13 = v3689;

    // 0x1410f82c3: mov r14, r12
    r14 = v3261;

    // 0x1410f82c6: xor r14, rbx
    r14 = v3693;

    // 0x1410f82cd: mov rcx, r14
    rcx = v3704;

    // 0x1410f82d4: mov r15, r14
    r15 = v3704;

    // 0x1410f82f6: add r10, r8
    r10 = v3536;

    // 0x1410f82f9: sub r15, r10
    r15 = v3764;

    // 0x1410f830d: add rcx, r10
    rcx = v3771;

    // 0x1410f8310: mov r15, rcx
    r15 = v3801;

    // 0x1410f8313: mov rax, qword ptr [rbp - 0x18]
    rax = v2673;

    // 0x1410f8317: mov rcx, qword ptr [rax + 0x158]
    rcx = v2059;

    // 0x1410f8328: mov r10, rcx
    r10 = v3813;

    // 0x1410f832b: mov rax, rcx
    rax = v3813;

    // 0x1410f832e: xor r10, r9
    r10 = t3;

    // 0x1410f8331: imul r10, r9
    r10 = t4;

    // 0x1410f8335: mov rcx, r10
    rcx = v3828;

    // 0x1410f8338: shr rcx, 0x3c
    rcx = t5;

    // 0x1410f833c: mov r8, r10
    r8 = v3828;

    // 0x1410f833f: shr r8, 0x20
    r8 = t6;

    // 0x1410f8343: shr r8, cl
    r8 = t7;

    // 0x1410f8350: mov rbx, rax
    rbx = v3819;

    // 0x1410f8353: xor rbx, r11
    rbx = t8;

    // 0x1410f8356: imul rbx, r11
    rbx = t9;

    // 0x1410f835a: mov rcx, rbx
    rcx = v3868;

    // 0x1410f835d: shr rcx, 0x3c
    rcx = t10;

    // 0x1410f8361: mov r14, rbx
    r14 = v3868;

    // 0x1410f8364: shr r14, 0x20
    r14 = t11;

    // 0x1410f8368: shr r14, cl
    r14 = t12;

    // 0x1410f836b: xor r8, r10
    r8 = t13;

    // 0x1410f836e: imul r8, r9
    r8 = t14;

    // 0x1410f8372: xor r14, rbx
    r14 = t15;

    // 0x1410f8375: imul r14, r11
    r14 = t16;

    // 0x1410f8379: xor r14, r8
    r14 = t17;

    // 0x1410f8386: xor r9, r14
    r9 = t18;

    // 0x1410f8393: mov r11, rax
    r11 = v3819;

    // 0x1410f8396: xor r11, r10
    r11 = t19;

    // 0x1410f8399: imul r11, r10
    r11 = t20;

    // 0x1410f839d: mov rcx, r11
    rcx = v3946;

    // 0x1410f83a0: shr rcx, 0x3c
    rcx = t21;

    // 0x1410f83a4: mov rbx, r11
    rbx = v3946;

    // 0x1410f83a7: shr rbx, 0x20
    rbx = t22;

    // 0x1410f83ab: shr rbx, cl
    rbx = t23;

    // 0x1410f83ae: xor rbx, r11
    rbx = t24;

    // 0x1410f83b1: imul rbx, r10
    rbx = t25;

    // 0x1410f83b5: xor rbx, r8
    rbx = t26;

    // 0x1410f83c2: xor rcx, rbx
    rcx = t27;

    // 0x1410f83d3: sub r11, r15
    r11 = v4011;

    // 0x1410f83e5: mov r14, r11
    r14 = v4034;

    // 0x1410f83e8: or rcx, r9
    rcx = t28;

    // 0x1410f83eb: sete bl
    rbx = t29;

    // 0x1410f83f8: mov r10, rax
    r10 = v3819;

    // 0x1410f83ff: xor r10, r9
    r10 = t30;

    // 0x1410f8402: imul r10, r9
    r10 = t31;

    // 0x1410f8406: mov rcx, r10
    rcx = v4071;

    // 0x1410f8409: shr rcx, 0x3c
    rcx = t32;

    // 0x1410f840d: mov r11, r10
    r11 = v4071;

    // 0x1410f8410: shr r11, 0x20
    r11 = t33;

    // 0x1410f8414: shr r11, cl
    r11 = t34;

    // 0x1410f8417: xor r11, r10
    r11 = t35;

    // 0x1410f841a: imul r11, r9
    r11 = t36;

    // 0x1410f8421: xor r11, r8
    r11 = t37;

    // 0x1410f8437: sete r12b
    r12 = t38;

    // 0x1410f8452: mov r10, rax
    r10 = v3819;

    // 0x1410f8455: xor r10, r9
    r10 = t39;

    // 0x1410f8458: imul r10, r9
    r10 = t40;

    // 0x1410f845c: mov rcx, r10
    rcx = v4170;

    // 0x1410f845f: shr rcx, 0x3c
    rcx = t41;

    // 0x1410f8463: mov r11, r10
    r11 = v4170;

    // 0x1410f8466: shr r11, 0x20
    r11 = t42;

    // 0x1410f846a: shr r11, cl
    r11 = t43;

    // 0x1410f846d: xor r11, r10
    r11 = t44;

    // 0x1410f8470: imul r11, r9
    r11 = t45;

    // 0x1410f8474: xor r11, r8
    r11 = t46;

    // 0x1410f8477: sub r11, r15
    r11 = v4210;

    // 0x1410f847e: sub r11, r14
    r11 = v4217;

    // 0x1410f8481: mov rax, r14
    rax = v4038;

    // 0x1410f8492: add r14, r11
    r14 = t47;

    // 0x1410f84af: mov r9, rdx
    r9 = v2796;

    // 0x1410f84c2: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2851;

    // 0x1410f84cd: sub rdi, r8
    rdi = v4311;

    // 0x1410f84e1: add r13, r8
    r13 = v4337;

    // 0x1410f84e8: add r13, rcx
    r13 = v4345;

    // 0x1410f84f8: mov r10, qword ptr [rbp - 0x18]
    r10 = v2673;

    // 0x1410f84fc: mov rdi, qword ptr [r10 + 0xa8]
    rdi = v2315;

    // 0x1410f852a: mov r11, rsi
    r11 = v2919;

    // 0x1410f8534: imul r8, rdx
    r8 = v4409;

    // 0x1410f856d: add rsi, rcx
    rsi = v4466;

    // 0x1410f8580: mov r8, rsi
    r8 = v4504;

    // 0x1410f859c: add rdx, r15
    rdx = v3809;

    // 0x1410f85a3: mov rax, qword ptr [r10]
    rax = v2710;

    // 0x1410f85a6: add rax, rdx
    rax = v4577;

    // 0x1410f85d7: sub rdx, rcx
    rdx = v4641;

    // 0x1410f85ea: add r8, rcx
    r8 = v4667;

    // 0x1410f85f1: add r8, rsi
    r8 = v4675;

    // 0x1410f863a: mov rdi, qword ptr [rbp - 0x78]
    rdi = v3261;

    // 0x1410f864f: mov rax, rdi
    rax = v4768;

    // 0x1410f8655: mov r14, rax
    r14 = v4779;

    // 0x1410f8658: mov rcx, rdx
    rcx = v4780;

    // 0x1410f866c: mov rax, rsi
    rax = v4761;

    // 0x1410f8672: mov r8, rax
    r8 = v4801;

    // 0x1410f8675: mov r9, rdx
    r9 = v4802;

    // 0x1410f867a: add r8, r14
    r8 = v4784;

    // 0x1410f86a7: mov rdx, r8
    rdx = v4818;

    // 0x1410f86ae: mov rsi, r8
    rsi = v4818;

    // 0x1410f86ef: mov rax, r8
    rax = v4818;

    // 0x1410f8762: mov rdi, rdx
    rdi = v5217;

    // 0x1410f876d: add r11, r10
    r11 = v5237;

    // 0x1410f877d: mov r9, qword ptr [rbp - 0x78]
    r9 = v3261;

    // 0x1410f8781: mov rsi, r9
    rsi = v5263;

    // 0x1410f8792: mov rax, rsi
    rax = v5267;

    // 0x1410f8798: mov r8, rax
    r8 = v5278;

    // 0x1410f87b5: mov rdx, r9
    rdx = v5263;

    // 0x1410f87d1: add rax, r8
    rax = v5283;

    // 0x1410f87e9: lea rsi, [rax + r8]
    rsi = v5385;

    // 0x1410f87ed: mov r9, rsi
    r9 = v5387;

    // 0x1410f87f0: sub rsi, r10
    rsi = v5387;

    // 0x1410f87f6: mov r10, rax
    r10 = v5352;

    // 0x1410f8826: mov r8, qword ptr [rbp - 0x18]
    r8 = v2673;

    // 0x1410f882a: mov r12, qword ptr [r8 + 8]
    r12 = v2048;

    // 0x1410f882e: mov rax, qword ptr [r8 + 0x30]
    rax = v2050;

    // 0x1410f8836: mov rax, qword ptr [r8 + 0x88]
    rax = v2058;

    // 0x1410f8841: mov rax, qword ptr [r8 + 0xe8]
    rax = v2051;

    // 0x1410f884f: mov rax, qword ptr [r8 + 0x150]
    rax = v2403;

    // 0x1410f8856: mov r9, qword ptr [r8 + 0x170]
    r9 = v2049;

    // 0x1410f886b: mov r9, qword ptr [rbp - 0x10]
    r9 = v2967;

    // 0x1410f8896: mov r9, qword ptr [rbp - 0x60]
    r9 = v4445;

    // 0x1410f88b6: sub rcx, rdi
    rcx = v5627;

    // 0x1410f88b9: add rdi, r11
    rdi = v5245;

    // 0x1410f88c9: mov r11, qword ptr [rbp - 0x28]
    r11 = v4619;

    // 0x1410f88d1: add rdx, rcx
    rdx = v5653;

    // 0x1410f88e5: mov r15, qword ptr [rbp - 0x38]
    r15 = v3819;

    // 0x1410f88e9: mov rdi, r15
    rdi = v5688;

    // 0x1410f88ec: xor rdi, rdx
    rdi = t48;

    // 0x1410f88ef: imul rdi, rdx
    rdi = t49;

    // 0x1410f88f3: mov rcx, rdi
    rcx = v5699;

    // 0x1410f88f6: shr rcx, 0x3c
    rcx = t50;

    // 0x1410f88fa: mov rsi, rdi
    rsi = v5699;

    // 0x1410f88fd: shr rsi, 0x20
    rsi = t51;

    // 0x1410f8901: shr rsi, cl
    rsi = t52;

    // 0x1410f890e: sub r9, qword ptr [rbp - 0x30]
    r9 = v5728;

    // 0x1410f8912: xor rsi, rdi
    rsi = t53;

    // 0x1410f8915: imul rsi, rdx
    rsi = t54;

    // 0x1410f8923: mov r8, r15
    r8 = v5688;

    // 0x1410f8926: xor r8, rdi
    r8 = t55;

    // 0x1410f8929: imul r8, rdi
    r8 = t56;

    // 0x1410f892d: mov rcx, r8
    rcx = v5760;

    // 0x1410f8930: shr rcx, 0x3c
    rcx = t57;

    // 0x1410f8934: mov rdx, r8
    rdx = v5760;

    // 0x1410f8937: shr rdx, 0x20
    rdx = t58;

    // 0x1410f893b: shr rdx, cl
    rdx = t59;

    // 0x1410f893e: xor rdx, r8
    rdx = t60;

    // 0x1410f8941: imul rdx, rdi
    rdx = t61;

    // 0x1410f8945: xor rsi, rdx
    rsi = t62;

    // 0x1410f8952: mov r8, r15
    r8 = v5688;

    // 0x1410f8955: xor r8, rdi
    r8 = t63;

    // 0x1410f8958: imul r8, rdi
    r8 = t64;

    // 0x1410f895c: mov rcx, r8
    rcx = v5818;

    // 0x1410f895f: shr rcx, 0x3c
    rcx = t65;

    // 0x1410f8963: mov r10, r8
    r10 = v5818;

    // 0x1410f8966: shr r10, 0x20
    r10 = t66;

    // 0x1410f896a: shr r10, cl
    r10 = t67;

    // 0x1410f8977: xor rcx, rsi
    rcx = t68;

    // 0x1410f897a: xor r10, r8
    r10 = t69;

    // 0x1410f897d: imul r10, rdi
    r10 = t70;

    // 0x1410f8981: xor r10, rdx
    r10 = t71;

    // 0x1410f898e: xor rsi, r10
    rsi = t72;

    // 0x1410f8991: mov r10, r11
    r10 = v5661;

    // 0x1410f8997: mov r11, qword ptr [rbp - 0x90]
    r11 = v4285;

    // 0x1410f89a8: mov r13, rdi
    r13 = v5896;

    // 0x1410f89af: or rsi, rcx
    rsi = t73;

    // 0x1410f89b2: sete bl
    rbx = t74;

    // 0x1410f89bf: mov rdi, r15
    rdi = v5688;

    // 0x1410f89c2: xor rdi, rsi
    rdi = t75;

    // 0x1410f89c5: imul rdi, rsi
    rdi = t76;

    // 0x1410f89c9: mov rcx, rdi
    rcx = v5935;

    // 0x1410f89cc: shr rcx, 0x3c
    rcx = t77;

    // 0x1410f89d0: mov r8, rdi
    r8 = v5935;

    // 0x1410f89d3: shr r8, 0x20
    r8 = t78;

    // 0x1410f89d7: shr r8, cl
    r8 = t79;

    // 0x1410f89dd: xor r8, rdi
    r8 = t80;

    // 0x1410f89e0: imul r8, rsi
    r8 = t81;

    // 0x1410f89e4: xor r8, rdx
    r8 = t82;

    // 0x1410f89f6: sete sil
    rsi = t83;

    // 0x1410f89fa: mov r10, rsi
    r10 = v6006;

    // 0x1410f8a07: mov rdi, r15
    rdi = v5688;

    // 0x1410f8a0a: xor rdi, rsi
    rdi = t84;

    // 0x1410f8a0d: imul rdi, rsi
    rdi = t85;

    // 0x1410f8a11: mov rcx, rdi
    rcx = v6021;

    // 0x1410f8a14: shr rcx, 0x3c
    rcx = t86;

    // 0x1410f8a18: mov r8, rdi
    r8 = v6021;

    // 0x1410f8a1b: shr r8, 0x20
    r8 = t87;

    // 0x1410f8a1f: shr r8, cl
    r8 = t88;

    // 0x1410f8a28: xor r8, rdi
    r8 = t89;

    // 0x1410f8a2b: imul r8, rsi
    r8 = t90;

    // 0x1410f8a2f: xor r8, rdx
    r8 = t91;

    // 0x1410f8a32: sub r8, qword ptr [rbp - 0x40]
    r8 = v6070;

    // 0x1410f8a36: sub r8, qword ptr [rbp - 0x48]
    r8 = v6077;

    // 0x1410f8a3a: sub r8, qword ptr [rbp - 0x50]
    r8 = v6085;

    // 0x1410f8a3e: sub r8, r9
    r8 = v6093;

    // 0x1410f8a4b: add rcx, r8
    rcx = t92;

    // 0x1410f8a4e: add r9, qword ptr [rbp - 0x58]
    r9 = v4579;

    // 0x1410f8a63: add rdx, rcx
    rdx = v6129;

    // 0x1410f8a6a: mov rdi, r11
    rdi = v5887;

    // 0x1410f8a75: mov rdx, r14
    rdx = v5546;

    // 0x1410f8a7b: sub r12, rdx
    r12 = v5486;

    // 0x1410f8a7e: mov r8, qword ptr [rbp - 0x98]
    r8 = v3331;

    // 0x1410f8a85: mov rcx, r8
    rcx = v6196;

    // 0x1410f8a8c: add rdx, rcx
    rdx = v6200;

    // 0x1410f8a9c: mov r9, r11
    r9 = v5887;

    // 0x1410f8a9f: sub rsi, rdx
    rsi = v6214;

    // 0x1410f8aaf: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v3735;

    // 0x1410f8ab6: or rsi, qword ptr [rbp - 0xc0]
    rsi = v3570;

    // 0x1410f8ac1: mov r11, rsi
    r11 = v6243;

    // 0x1410f8ac8: sub rax, rdx
    rax = v5527;

    // 0x1410f8acb: add rdx, rdi
    rdx = v6250;

    // 0x1410f8ace: sub rax, rdi
    rax = v6267;

    // 0x1410f8ad1: add rdi, rcx
    rdi = v6200;

    // 0x1410f8ad4: sub r12, rdi
    r12 = v6188;

    // 0x1410f8ad7: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4141;

    // 0x1410f8ade: or rcx, qword ptr [rbp - 0xb0]
    rcx = v4021;

    // 0x1410f8ae9: or rcx, r13
    rcx = v5902;

    // 0x1410f8af0: mov rbx, rcx
    rbx = v6327;

    // 0x1410f8af3: add rdx, rax
    rdx = v6334;

    // 0x1410f8af6: sub r12, rax
    r12 = v6299;

    // 0x1410f8b01: add r12, rdx
    r12 = v6340;

    // 0x1410f8b18: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4376;

    // 0x1410f8b1f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5501;

    // 0x1410f8b23: sub rcx, rdi
    rcx = t93;

    // 0x1410f8b26: add rcx, rax
    rcx = t94;

    // 0x1410f8b29: mov rsi, qword ptr [rbp - 8]
    rsi = v5488;

    // 0x1410f8b2d: sub rsi, rdi
    rsi = t95;

    // 0x1410f8b30: mov rax, r8
    rax = v6196;

    // 0x1410f8b37: sub rcx, rax
    rcx = v6411;

    // 0x1410f8b44: add rdx, rcx
    rdx = t96;

    // 0x1410f8b47: lea rcx, [rax + rdi]
    rcx = v6401;

    // 0x1410f8b4b: sub rsi, rax
    rsi = v6421;

    // 0x1410f8b52: add rcx, rdx
    rcx = v6453;

    // 0x1410f8b55: sub rsi, rdx
    rsi = v6455;

    // 0x1410f8b58: or rbx, r10
    rbx = v6052;

    // 0x1410f8b63: add rsi, rcx
    rsi = v6467;

    // 0x1410f8b6d: or eax, r15d
    rax = t97;

    // 0x1410f8b70: lea esi, [r14 + r15]
    rsi = t98;

    // 0x1410f8b74: mov edi, esi
    rdi = t98;

    // 0x1410f8b84: and edi, r11d
    rdi = t99;

    // 0x1410f8b8a: mov rdx, r15
    rdx = v5688;

    // 0x1410f8b8d: shr rdx, 0x15
    rdx = t100;

    // 0x1410f8b91: mov rcx, r14
    rcx = v5546;

    // 0x1410f8b9e: lea r10d, [rcx + rdx]
    r10 = t101;

    // 0x1410f8ba2: or ecx, edx
    rcx = t102;

    // 0x1410f8ba8: seta bl
    rbx = t103;

    // 0x1410f8baf: seta al
    rax = t104;

    // 0x1410f8bb5: add r10d, ebx
    r10 = t105;

    // 0x1410f8bb8: mov r9d, ebx
    r9 = t106;

    // 0x1410f8bbb: mov ebx, r10d
    rbx = t105;

    // 0x1410f8bbe: sub r10d, ecx
    r10 = t107;

    // 0x1410f8bc1: sub r10d, eax
    r10 = t108;

    // 0x1410f8bc4: mov edi, r10d
    rdi = t108;

    // 0x1410f8bc7: shl r10, 0x15
    r10 = t109;

    // 0x1410f8bcb: or rsi, r10
    rsi = v6686;

    // 0x1410f8bce: and ebx, r11d
    rbx = t110;

    // 0x1410f8bd1: and edi, r11d
    rdi = t111;

    // 0x1410f8bd4: mov r13, r14
    r13 = v5546;

    // 0x1410f8bd7: mov r12, r14
    r12 = v5546;

    // 0x1410f8bf1: mov r10, r15
    r10 = v5688;

    // 0x1410f8bf4: shr r10, 0x2a
    r10 = t112;

    // 0x1410f8bfc: lea eax, [r10 + r13]
    rax = t113;

    // 0x1410f8c00: or r13d, r10d
    r13 = t114;

    // 0x1410f8c09: seta r10b
    r10 = t115;

    // 0x1410f8c0d: mov r14d, r9d
    r14 = t106;

    // 0x1410f8c17: add edx, r9d
    rdx = t116;

    // 0x1410f8c23: sete r9b
    r9 = t117;

    // 0x1410f8c27: mov r8d, r9d
    r8 = t118;

    // 0x1410f8c2a: and r8d, r14d
    r8 = t119;

    // 0x1410f8c2d: or r8d, r10d
    r8 = t120;

    // 0x1410f8c35: seta r14b
    r14 = t121;

    // 0x1410f8c39: mov edi, dword ptr [rbp - 0x10]
    rdi = t122;

    // 0x1410f8c3c: add ecx, edi
    rcx = t123;

    // 0x1410f8c3e: neg ecx
    rcx = t124;

    // 0x1410f8c48: sete bl
    rbx = t125;

    // 0x1410f8c55: and rdx, rsi
    rdx = t126;

    // 0x1410f8c58: mov esi, ebx
    rsi = t127;

    // 0x1410f8c5a: and esi, edi
    rsi = t128;

    // 0x1410f8c5c: or esi, r14d
    rsi = t129;

    // 0x1410f8c5f: add eax, r8d
    rax = t130;

    // 0x1410f8c62: mov edi, eax
    rdi = t130;

    // 0x1410f8c64: and edi, r11d
    rdi = t131;

    // 0x1410f8c67: sub eax, r13d
    rax = t132;

    // 0x1410f8c6a: sub eax, esi
    rax = t133;

    // 0x1410f8c6c: and r11d, eax
    r11 = t134;

    // 0x1410f8c6f: shl rax, 0x2a
    rax = t135;

    // 0x1410f8c73: or rdx, rax
    rdx = t136;

    // 0x1410f8c76: mov rax, r12
    rax = v6718;

    // 0x1410f8c7d: shr r15, 0x3f
    r15 = t137;

    // 0x1410f8c81: mov ecx, r15d
    rcx = t138;

    // 0x1410f8c84: xor cl, al
    rcx = t139;

    // 0x1410f8c86: or r15b, al
    r15 = v7005;

    // 0x1410f8c89: xor r15b, cl
    r15 = t140;

    // 0x1410f8ca0: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4687;

    // 0x1410f8ca7: mov r12, qword ptr [rbp - 0xd8]
    r12 = v5667;

    // 0x1410f8cb2: and r9b, byte ptr [rbp - 0x84]
    r9 = t141;

    // 0x1410f8cb9: or r10b, r9b
    r10 = t142;

    // 0x1410f8cbc: add r8d, dword ptr [rbp - 0x20]
    r8 = t143;

    // 0x1410f8cc7: sete al
    rax = t144;

    // 0x1410f8cca: and al, r10b
    rax = t145;

    // 0x1410f8ccd: or al, byte ptr [rbp - 0x38]
    rax = t146;

    // 0x1410f8cd0: xor al, r15b
    rax = t147;

    // 0x1410f8cd6: mov r12, qword ptr [rbp - 0x18]
    r12 = v2673;

    // 0x1410f8cda: mov r15, qword ptr [rbp - 0x50]
    r15 = v6141;

    // 0x1410f8ce2: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6371;

    // 0x1410f8cee: mov rcx, qword ptr [rbp - 8]
    rcx = v6505;

    // 0x1410f8cf7: seta cl
    rcx = t148;

    // 0x1410f8cfa: and bl, byte ptr [rbp - 0x10]
    rbx = t149;

    // 0x1410f8cfd: or r14b, bl
    r14 = t150;

    // 0x1410f8d00: add esi, r13d
    rsi = t151;

    // 0x1410f8d03: neg esi
    rsi = t152;

    // 0x1410f8d0b: sete bl
    rbx = t153;

    // 0x1410f8d0e: and bl, r14b
    rbx = t154;

    // 0x1410f8d11: or bl, cl
    rbx = t155;

    // 0x1410f8d13: xor bl, al
    rbx = t156;

    // 0x1410f8d15: movzx eax, bl
    rax = t157;

    // 0x1410f8d18: shl rax, 0x3f
    rax = t158;

    // 0x1410f8d1c: btr rdx, 0x3f
    rdx = t159;

    // 0x1410f8d21: or rdx, rax
    rdx = t160;

    // 0x1410f8d24: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5514;

    // 0x1410f8d2b: sub rdi, rdx
    rdi = t161;

    // 0x1410f8d2e: mov rax, rdi
    rax = v7254;

    // 0x1410f8d31: mov r8, qword ptr [rbp - 0x98]
    r8 = v3331;

    // 0x1410f8d3c: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5550;

    // 0x1410f8d43: mov rcx, rsi
    rcx = v7270;

    // 0x1410f8d46: sub rcx, rdx
    rcx = t162;

    // 0x1410f8d49: add rdx, rax
    rdx = v7245;

    // 0x1410f8d4c: sub rcx, rax
    rcx = v7274;

    // 0x1410f8d4f: sub rdi, rax
    rdi = v7254;

    // 0x1410f8d52: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6243;

    // 0x1410f8d5a: add rdx, rcx
    rdx = v7282;

    // 0x1410f8d5d: sub rdi, rcx
    rdi = v7298;

    // 0x1410f8d65: add rdi, rdx
    rdi = v7312;

    // 0x1410f8d70: mov rax, qword ptr [rbp - 0x78]
    rax = v3261;

    // 0x1410f8d74: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v5546;

    // 0x1410f8d7b: sub rcx, rax
    rcx = v7353;

    // 0x1410f8d82: add rax, rcx
    rax = v7363;

    // 0x1410f8d85: mov rdx, rcx
    rdx = v7363;

    // 0x1410f8d88: mov rcx, qword ptr [rbp - 0x70]
    rcx = v5217;

    // 0x1410f8d8c: sub rcx, rax
    rcx = v7377;

    // 0x1410f8d8f: mov r13, qword ptr [rbp - 0x58]
    r13 = v6309;

    // 0x1410f8d97: mov rdi, qword ptr [rbp - 0x60]
    rdi = v5609;

    // 0x1410f8d9b: sub rdi, rax
    rdi = v7393;

    // 0x1410f8d9e: add rax, rcx
    rax = v7389;

    // 0x1410f8da1: sub rdi, rcx
    rdi = v7395;

    // 0x1410f8da4: add rcx, rdx
    rcx = v7375;

    // 0x1410f8da7: mov r11, qword ptr [rbp - 0x30]
    r11 = v5896;

    // 0x1410f8daf: add rax, rdi
    rax = v7429;

    // 0x1410f8db2: add rcx, rdi
    rcx = v7429;

    // 0x1410f8db8: mov r14, qword ptr [rbp - 0x28]
    r14 = v6052;

    // 0x1410f8dc0: add rcx, rax
    rcx = v7433;

    // 0x1410f8dcb: mov r9, qword ptr [rbp - 0x68]
    r9 = v5529;

    // 0x1410f8dcf: sub r9, rsi
    r9 = v7482;

    // 0x1410f8dd2: mov r10, rsi
    r10 = v7270;

    // 0x1410f8ddf: mov rdx, r8
    rdx = v7264;

    // 0x1410f8df8: add r10, rdx
    r10 = v7508;

    // 0x1410f8e05: mov r8, qword ptr [rbp - 0x90]
    r8 = v4285;

    // 0x1410f8e0f: sub rsi, r10
    rsi = v7524;

    // 0x1410f8e23: add rdx, rdi
    rdx = v7549;

    // 0x1410f8e26: sub r9, rdx
    r9 = v7484;

    // 0x1410f8e36: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4376;

    // 0x1410f8e3d: sub rsi, r10
    rsi = v7578;

    // 0x1410f8e47: sub rsi, rdi
    rsi = v7588;

    // 0x1410f8e4a: mov r8, r13
    r8 = v7387;

    // 0x1410f8e51: sub rsi, r8
    rsi = v7598;

    // 0x1410f8e54: mov rdi, rsi
    rdi = v7612;

    // 0x1410f8e64: add rdx, r8
    rdx = v7608;

    // 0x1410f8e67: sub r9, r8
    r9 = v7561;

    // 0x1410f8e6e: add rdx, rsi
    rdx = v7648;

    // 0x1410f8e71: sub r9, rsi
    r9 = v7640;

    // 0x1410f8e74: mov rsi, r9
    rsi = v7660;

    // 0x1410f8e7b: add rsi, rdx
    rsi = v7652;

    // 0x1410f8e90: add rdx, rcx
    rdx = v7693;

    // 0x1410f8e9b: sub rcx, rdx
    rcx = v7504;

    // 0x1410f8ea8: lea rsi, [rcx + r8]
    rsi = v7715;

    // 0x1410f8eb4: sub rcx, rsi
    rcx = v7707;

    // 0x1410f8ec1: add rdi, rcx
    rdi = v7731;

    // 0x1410f8ecc: sub rcx, rdi
    rcx = v7723;

    // 0x1410f8ecf: lea r9, [rcx + r8]
    r9 = v7715;

    // 0x1410f8edb: sub rcx, r9
    rcx = v7745;

    // 0x1410f8ee8: add r10, rcx
    r10 = v7767;

    // 0x1410f8eef: sub rcx, r10
    rcx = v7759;

    // 0x1410f8ef2: add rcx, r8
    rcx = v7715;

    // 0x1410f8ef9: add rax, qword ptr [rbp - 0x80]
    rax = v2792;

    // 0x1410f8efd: add rax, rdx
    rax = v7801;

    // 0x1410f8f00: add rax, rsi
    rax = v7809;

    // 0x1410f8f03: add rax, rdi
    rax = v7817;

    // 0x1410f8f06: add rax, r9
    rax = v7825;

    // 0x1410f8f09: add rax, r10
    rax = v7833;

    // 0x1410f8f0c: add rax, rcx
    rax = v7841;

    // 0x1410f8f26: pop rbp
    rbp = v2057;

    // 0x140445f70: mov rsp, r12
    rsp = v7126;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7141;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7154;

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
    r9 = v7332;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7463;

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
    rdx = v7674;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v7907;

    // 0x14014ff7b: mov rax, rcx
    rax = v7901;

    // 0x14014ff88: mov r10, rsi
    r10 = v8035;

    // 0x14014ff8b: imul r10, r8
    r10 = t163;

    // 0x14014ff8f: mov rbx, r10
    rbx = v8043;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t164;

    // 0x14014ff96: mov rcx, r10
    rcx = v8043;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t165;

    // 0x14014ff9d: shr rbx, cl
    rbx = t166;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v7957;

    // 0x14014ffa3: xor rbx, r10
    rbx = t167;

    // 0x14014ffa6: imul rbx, r8
    rbx = t168;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t169;

    // 0x14014ffb1: or rax, r9
    rax = v7931;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t170;

    // 0x14014ffc9: neg rcx
    rcx = t171;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t172;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t173;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t174;

    // 0x14014fff8: imul rdx, rbx
    rdx = t175;

    // 0x140150003: sub r9, rdx
    r9 = t176;

    // 0x140150006: mov rdx, rax
    rdx = v8099;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t177;
    *(uint8_t*)0x7fff001fee4e = t178;
    *(uint8_t*)0x7fff001fee4d = t179;
    *(uint8_t*)0x7fff001fee4c = t180;
    *(uint8_t*)0x7fff001fee4b = t181;
    *(uint8_t*)0x7fff001fee4a = t182;
    *(uint8_t*)0x7fff001fee49 = t183;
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
    *(uint8_t*)0x7fff001fee77 = t184;
    *(uint8_t*)0x7fff001fee76 = t185;
    *(uint8_t*)0x7fff001fee75 = t186;
    *(uint8_t*)0x7fff001fee74 = t187;
    *(uint8_t*)0x7fff001fee73 = t188;
    *(uint8_t*)0x7fff001fee72 = t189;
    *(uint8_t*)0x7fff001fee71 = t190;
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
    *(uint8_t*)0x7fff001fee97 = t191;
    *(uint8_t*)0x7fff001fee96 = t192;
    *(uint8_t*)0x7fff001fee95 = t193;
    *(uint8_t*)0x7fff001fee94 = t194;
    *(uint8_t*)0x7fff001fee93 = t195;
    *(uint8_t*)0x7fff001fee92 = t196;
    *(uint8_t*)0x7fff001fee91 = t197;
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
    *(uint8_t*)0x7fff001feecf = t198;
    *(uint8_t*)0x7fff001feece = t199;
    *(uint8_t*)0x7fff001feecd = t200;
    *(uint8_t*)0x7fff001feecc = t201;
    *(uint8_t*)0x7fff001feecb = t202;
    *(uint8_t*)0x7fff001feeca = t203;
    *(uint8_t*)0x7fff001feec9 = t204;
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
    *(uint8_t*)0x7fff001fee27 = t205;
    *(uint8_t*)0x7fff001fee26 = t206;
    *(uint8_t*)0x7fff001fee25 = t207;
    *(uint8_t*)0x7fff001fee24 = t208;
    *(uint8_t*)0x7fff001fee23 = t209;
    *(uint8_t*)0x7fff001fee22 = t210;
    *(uint8_t*)0x7fff001fee21 = t211;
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
    *(uint8_t*)0x7fff001fef2f = t212;
    *(uint8_t*)0x7fff001fef2e = t213;
    *(uint8_t*)0x7fff001fef2d = t214;
    *(uint8_t*)0x7fff001fef2c = t215;
    *(uint8_t*)0x7fff001fef2b = t216;
    *(uint8_t*)0x7fff001fef2a = t217;
    *(uint8_t*)0x7fff001fef29 = t218;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t219;
    *(uint8_t*)0x7fff001fef3e = t220;
    *(uint8_t*)0x7fff001fef3d = t221;
    *(uint8_t*)0x7fff001fef3c = t222;
    *(uint8_t*)0x7fff001fef3b = t223;
    *(uint8_t*)0x7fff001fef3a = t224;
    *(uint8_t*)0x7fff001fef39 = t225;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t226;
    *(uint8_t*)0x7fff001fef46 = t227;
    *(uint8_t*)0x7fff001fef45 = t228;
    *(uint8_t*)0x7fff001fef44 = t229;
    *(uint8_t*)0x7fff001fef43 = t230;
    *(uint8_t*)0x7fff001fef42 = t231;
    *(uint8_t*)0x7fff001fef41 = t232;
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
    *(uint8_t*)0x7fff001fef67 = t233;
    *(uint8_t*)0x7fff001fef66 = t234;
    *(uint8_t*)0x7fff001fef65 = t235;
    *(uint8_t*)0x7fff001fef64 = t236;
    *(uint8_t*)0x7fff001fef63 = t237;
    *(uint8_t*)0x7fff001fef62 = t238;
    *(uint8_t*)0x7fff001fef61 = t239;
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
    *(uint8_t*)0x7fff001fef97 = t240;
    *(uint8_t*)0x7fff001fef96 = t241;
    *(uint8_t*)0x7fff001fef95 = t242;
    *(uint8_t*)0x7fff001fef94 = t243;
    *(uint8_t*)0x7fff001fef93 = t244;
    *(uint8_t*)0x7fff001fef92 = t245;
    *(uint8_t*)0x7fff001fef91 = t246;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t247;
    *(uint8_t*)0x7fff001fef9e = t248;
    *(uint8_t*)0x7fff001fef9d = t249;
    *(uint8_t*)0x7fff001fef9c = t250;
    *(uint8_t*)0x7fff001fef9b = t251;
    *(uint8_t*)0x7fff001fef9a = t252;
    *(uint8_t*)0x7fff001fef99 = t253;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d14a: movups xmmword ptr [rsp + 0x168], xmm0
    *(uint8_t*)0x7fff001fefa7 = 0x0;
    *(uint8_t*)0x7fff001fefa6 = 0x0;
    *(uint8_t*)0x7fff001fefa5 = 0x0;
    *(uint8_t*)0x7fff001fefa4 = 0x0;
    *(uint8_t*)0x7fff001fefa3 = 0x0;
    *(uint8_t*)0x7fff001fefa2 = 0x0;
    *(uint8_t*)0x7fff001fefa1 = 0x0;
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t254;
    *(uint8_t*)0x7fff001fefb6 = t255;
    *(uint8_t*)0x7fff001fefb5 = t256;
    *(uint8_t*)0x7fff001fefb4 = t257;
    *(uint8_t*)0x7fff001fefb3 = t258;
    *(uint8_t*)0x7fff001fefb2 = t259;
    *(uint8_t*)0x7fff001fefb1 = t260;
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

    // 0x1403d6070: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x14171f642: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x14171f653: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410f7fa7: push rbp
    *(uint8_t*)0x7fff001fee37 = t233;
    *(uint8_t*)0x7fff001fee36 = t234;
    *(uint8_t*)0x7fff001fee35 = t235;
    *(uint8_t*)0x7fff001fee34 = t236;
    *(uint8_t*)0x7fff001fee33 = t237;
    *(uint8_t*)0x7fff001fee32 = t238;
    *(uint8_t*)0x7fff001fee31 = t239;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410f7fca: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xee;
    *(uint64_t*)0x7fff001fee18 = v2673;

    // 0x1410f7fe8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xc1ab1b76796aafcf;

    // 0x1410f7ffb: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xc1ab1b76796aafd0;

    // 0x1410f801c: mov qword ptr [rbp - 0x80], rsi
    *(uint8_t*)0x7fff001fedb7 = 0x0;
    *(uint8_t*)0x7fff001fedb6 = 0x0;
    *(uint8_t*)0x7fff001fedb5 = 0x0;
    *(uint8_t*)0x7fff001fedb4 = 0x1;
    *(uint8_t*)0x7fff001fedb3 = 0x40;
    *(uint8_t*)0x7fff001fedb2 = 0x0;
    *(uint8_t*)0x7fff001fedb1 = 0x3d;
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1410f8033: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0xa67f65676e08d9be;

    // 0x1410f805a: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0xfd;
    *(uint8_t*)0x7fff001fee26 = 0x25;
    *(uint8_t*)0x7fff001fee25 = 0xf;
    *(uint8_t*)0x7fff001fee24 = 0x97;
    *(uint64_t*)0x7fff001fee20 = v2967;

    // 0x1410f8185: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x45a03dffded69163;

    // 0x1410f8195: mov qword ptr [rbp - 0x98], rcx
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3331;

    // 0x1410f8244: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2851;

    // 0x1410f825c: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v3570;

    // 0x1410f827b: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v3261;

    // 0x1410f82b0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xeccda3b432c1cc81;

    // 0x1410f82e5: mov qword ptr [rbp - 0xb8], r13
    *(uint8_t*)0x7fff001fed7f = 0x0;
    *(uint8_t*)0x7fff001fed7e = 0x0;
    *(uint8_t*)0x7fff001fed7d = 0x0;
    *(uint8_t*)0x7fff001fed7c = 0x0;
    *(uint8_t*)0x7fff001fed7b = 0x0;
    *(uint8_t*)0x7fff001fed7a = 0x0;
    *(uint8_t*)0x7fff001fed79 = 0x0;
    *(uint64_t*)0x7fff001fed78 = v3735;

    // 0x1410f83da: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v4021;

    // 0x1410f83fb: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t261;
    *(uint8_t*)0x7fff001fedfe = t262;
    *(uint8_t*)0x7fff001fedfd = t263;
    *(uint8_t*)0x7fff001fedfc = t264;
    *(uint8_t*)0x7fff001fedfb = t265;
    *(uint8_t*)0x7fff001fedfa = t266;
    *(uint8_t*)0x7fff001fedf9 = t267;
    *(uint64_t*)0x7fff001fedf8 = v3819;

    // 0x1410f842e: cmp r11, rcx
    *(bytes<0>*)<sym> = t268;

    // 0x1410f8441: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v4141;

    // 0x1410f847a: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3809;

    // 0x1410f8484: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v4038;

    // 0x1410f8506: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v4376;

    // 0x1410f852d: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v2919;

    // 0x1410f853b: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v4445;

    // 0x1410f8594: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v4541;

    // 0x1410f859f: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v4558;

    // 0x1410f85a9: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v4579;

    // 0x1410f85bd: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x9b290d6a2c6f3b84;

    // 0x1410f85c3: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4619;

    // 0x1410f85f4: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x3b;
    *(uint8_t*)0x7fff001fed46 = 0xde;
    *(uint8_t*)0x7fff001fed45 = 0x36;
    *(uint8_t*)0x7fff001fed44 = 0x93;
    *(uint8_t*)0x7fff001fed43 = 0x15;
    *(uint8_t*)0x7fff001fed42 = 0xe;
    *(uint8_t*)0x7fff001fed41 = 0xde;
    *(uint64_t*)0x7fff001fed40 = v4687;

    // 0x1410f8605: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x5b;
    *(uint8_t*)0x7fff001feda6 = 0x80;
    *(uint8_t*)0x7fff001feda5 = 0xe9;
    *(uint8_t*)0x7fff001feda4 = 0xc7;
    *(uint8_t*)0x7fff001feda3 = 0x81;
    *(uint8_t*)0x7fff001feda2 = 0x2e;
    *(uint8_t*)0x7fff001feda1 = 0xe;
    *(uint64_t*)0x7fff001feda0 = v4285;

    // 0x1410f86be: cmp r15d, ecx
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f86c7: cmp eax, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f870f: cmp r15d, eax
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f8717: test edx, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f872b: test esi, 0x3ffffff
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f8738: cmp r12d, r15d
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f8765: mov qword ptr [rbp - 0x70], rdx
    *(uint8_t*)0x7fff001fedc7 = 0x51;
    *(uint8_t*)0x7fff001fedc6 = 0x5a;
    *(uint8_t*)0x7fff001fedc5 = 0x8;
    *(uint8_t*)0x7fff001fedc4 = 0xd0;
    *(uint8_t*)0x7fff001fedc3 = 0x96;
    *(uint8_t*)0x7fff001fedc2 = 0x27;
    *(uint8_t*)0x7fff001fedc1 = 0xa3;
    *(uint64_t*)0x7fff001fedc0 = v5217;

    // 0x1410f881b: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f8823: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f8832: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t269;
    *(uint8_t*)0x7fff001fee2e = t270;
    *(uint8_t*)0x7fff001fee2d = t271;
    *(uint8_t*)0x7fff001fee2c = t272;
    *(uint8_t*)0x7fff001fee2b = t273;
    *(uint8_t*)0x7fff001fee2a = t274;
    *(uint8_t*)0x7fff001fee29 = t275;
    *(uint64_t*)0x7fff001fee28 = v5488;

    // 0x1410f883d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t276;
    *(uint8_t*)0x7fff001fee16 = t277;
    *(uint8_t*)0x7fff001fee15 = t278;
    *(uint8_t*)0x7fff001fee14 = t279;
    *(uint8_t*)0x7fff001fee13 = t280;
    *(uint8_t*)0x7fff001fee12 = t281;
    *(uint8_t*)0x7fff001fee11 = t282;
    *(uint64_t*)0x7fff001fee10 = v5501;

    // 0x1410f8848: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t283;
    *(uint8_t*)0x7fff001fed4e = t284;
    *(uint8_t*)0x7fff001fed4d = t285;
    *(uint8_t*)0x7fff001fed4c = t286;
    *(uint8_t*)0x7fff001fed4b = t287;
    *(uint8_t*)0x7fff001fed4a = t288;
    *(uint8_t*)0x7fff001fed49 = t289;
    *(uint64_t*)0x7fff001fed48 = v5514;

    // 0x1410f885d: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t290;
    *(uint8_t*)0x7fff001fedce = t291;
    *(uint8_t*)0x7fff001fedcd = t292;
    *(uint8_t*)0x7fff001fedcc = t293;
    *(uint8_t*)0x7fff001fedcb = t294;
    *(uint8_t*)0x7fff001fedca = t295;
    *(uint8_t*)0x7fff001fedc9 = t296;
    *(uint64_t*)0x7fff001fedc8 = v5529;

    // 0x1410f8881: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v5550;

    // 0x1410f889a: mov qword ptr [r8 + r9], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v5546;

    // 0x1410f88af: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x88;
    *(uint8_t*)0x7fff001fedd6 = 0xfe;
    *(uint8_t*)0x7fff001fedd5 = 0x3a;
    *(uint8_t*)0x7fff001fedd4 = 0x78;
    *(uint8_t*)0x7fff001fedd3 = 0x2c;
    *(uint8_t*)0x7fff001fedd2 = 0xac;
    *(uint8_t*)0x7fff001fedd1 = 0xb7;
    *(uint64_t*)0x7fff001fedd0 = v5609;

    // 0x1410f88d4: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x14;
    *(uint8_t*)0x7fff001fed59 = 0xff;
    *(uint64_t*)0x7fff001fed58 = v5667;

    // 0x1410f89ab: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v5896;

    // 0x1410f89f3: cmp r8, rcx
    *(bytes<0>*)<sym> = t297;

    // 0x1410f8a66: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x32;
    *(uint8_t*)0x7fff001fede6 = 0x81;
    *(uint8_t*)0x7fff001fede5 = 0xb5;
    *(uint8_t*)0x7fff001fede4 = 0x95;
    *(uint8_t*)0x7fff001fede3 = 0xff;
    *(uint8_t*)0x7fff001fede2 = 0x18;
    *(uint8_t*)0x7fff001fede1 = 0xb4;
    *(uint64_t*)0x7fff001fede0 = v6141;

    // 0x1410f8ac4: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6243;

    // 0x1410f8ae5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v6309;

    // 0x1410f8af9: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v6052;

    // 0x1410f8b04: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v6371;

    // 0x1410f8b5b: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v6483;

    // 0x1410f8b66: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t298;
    *(uint8_t*)0x7fff001fee2e = t299;
    *(uint8_t*)0x7fff001fee2d = t300;
    *(uint8_t*)0x7fff001fee2c = t301;
    *(uint8_t*)0x7fff001fee2b = t302;
    *(uint8_t*)0x7fff001fee2a = t303;
    *(uint8_t*)0x7fff001fee29 = t304;
    *(uint64_t*)0x7fff001fee28 = v6505;

    // 0x1410f8b6d: or eax, r15d
    *(bytes<0>*)<sym> = t305;

    // 0x1410f8b70: lea esi, [r14 + r15]
    *(bytes<0>*)<sym> = t305;

    // 0x1410f8b84: and edi, r11d
    *(bytes<0>*)<sym> = t306;

    // 0x1410f8b9e: lea r10d, [rcx + rdx]
    *(bytes<0>*)<sym> = t307;

    // 0x1410f8ba2: or ecx, edx
    *(bytes<0>*)<sym> = t307;

    // 0x1410f8ba6: cmp eax, edi
    *(bytes<0>*)<sym> = t308;

    // 0x1410f8bad: cmp esi, edi
    *(bytes<0>*)<sym> = t308;

    // 0x1410f8bb2: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = t309;

    // 0x1410f8bb5: add r10d, ebx
    *(bytes<0>*)<sym> = t310;

    // 0x1410f8bb8: mov r9d, ebx
    *(bytes<0>*)<sym> = t311;

    // 0x1410f8bbe: sub r10d, ecx
    *(bytes<0>*)<sym> = t312;

    // 0x1410f8bc1: sub r10d, eax
    *(bytes<0>*)<sym> = t313;

    // 0x1410f8bce: and ebx, r11d
    *(bytes<0>*)<sym> = t314;

    // 0x1410f8bd1: and edi, r11d
    *(bytes<0>*)<sym> = t315;

    // 0x1410f8bda: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v5546;

    // 0x1410f8beb: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1410f8bf8: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t316;
    *(uint8_t*)0x7fff001fee16 = t317;
    *(uint8_t*)0x7fff001fee15 = t318;
    *(uint8_t*)0x7fff001fee14 = t319;
    *(uint8_t*)0x7fff001fee13 = t320;
    *(uint8_t*)0x7fff001fee12 = t321;
    *(uint8_t*)0x7fff001fee11 = t322;
    *(uint64_t*)0x7fff001fee10 = v6756;

    // 0x1410f8bfc: lea eax, [r10 + r13]
    *(bytes<0>*)<sym> = t323;

    // 0x1410f8c00: or r13d, r10d
    *(bytes<0>*)<sym> = t323;

    // 0x1410f8c06: cmp r8d, ebx
    *(bytes<0>*)<sym> = t324;

    // 0x1410f8c10: mov dword ptr [rbp - 0x84], r9d
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = t325;
    *(uint32_t*)0x7fff001fedac = v6661;

    // 0x1410f8c17: add edx, r9d
    *(bytes<0>*)<sym> = t326;

    // 0x1410f8c1d: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t327;

    // 0x1410f8c27: mov r8d, r9d
    *(bytes<0>*)<sym> = t328;

    // 0x1410f8c2a: and r8d, r14d
    *(bytes<0>*)<sym> = t329;

    // 0x1410f8c2d: or r8d, r10d
    *(bytes<0>*)<sym> = t330;

    // 0x1410f8c33: cmp edi, ebx
    *(bytes<0>*)<sym> = t331;

    // 0x1410f8c39: mov edi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t309;

    // 0x1410f8c3c: add ecx, edi
    *(bytes<0>*)<sym> = t332;

    // 0x1410f8c3e: neg ecx
    *(bytes<0>*)<sym> = t333;

    // 0x1410f8c42: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t334;

    // 0x1410f8c58: mov esi, ebx
    *(bytes<0>*)<sym> = t335;

    // 0x1410f8c5a: and esi, edi
    *(bytes<0>*)<sym> = t336;

    // 0x1410f8c5c: or esi, r14d
    *(bytes<0>*)<sym> = t337;

    // 0x1410f8c5f: add eax, r8d
    *(bytes<0>*)<sym> = t338;

    // 0x1410f8c64: and edi, r11d
    *(bytes<0>*)<sym> = t339;

    // 0x1410f8c67: sub eax, r13d
    *(bytes<0>*)<sym> = t340;

    // 0x1410f8c6a: sub eax, esi
    *(bytes<0>*)<sym> = t341;

    // 0x1410f8c6c: and r11d, eax
    *(bytes<0>*)<sym> = t342;

    // 0x1410f8c81: mov ecx, r15d
    *(bytes<0>*)<sym> = t343;

    // 0x1410f8c8c: cmp dword ptr [rbp - 0x88], edi
    *(bytes<0>*)<sym> = t344;

    // 0x1410f8cae: mov qword ptr [rax + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v7052;

    // 0x1410f8cbc: add r8d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t345;

    // 0x1410f8cc0: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t346;

    // 0x1410f8cd3: cmp r11d, edi
    *(bytes<0>*)<sym> = t347;

    // 0x1410f8cde: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = 0x32;
    *(uint8_t*)0x7fff001fee46 = 0x81;
    *(uint8_t*)0x7fff001fee45 = 0xb5;
    *(uint8_t*)0x7fff001fee44 = 0x95;
    *(uint8_t*)0x7fff001fee43 = 0xff;
    *(uint8_t*)0x7fff001fee42 = 0x18;
    *(uint8_t*)0x7fff001fee41 = 0xb4;
    *(uint64_t*)0x7fff001fee40 = v7128;

    // 0x1410f8ce9: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v7141;

    // 0x1410f8cf2: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t348;
    *(uint8_t*)0x7fff001fee76 = t349;
    *(uint8_t*)0x7fff001fee75 = t350;
    *(uint8_t*)0x7fff001fee74 = t351;
    *(uint8_t*)0x7fff001fee73 = t352;
    *(uint8_t*)0x7fff001fee72 = t353;
    *(uint8_t*)0x7fff001fee71 = t354;
    *(uint64_t*)0x7fff001fee70 = v7154;

    // 0x1410f8d00: add esi, r13d
    *(bytes<0>*)<sym> = t355;

    // 0x1410f8d03: neg esi
    *(bytes<0>*)<sym> = t356;

    // 0x1410f8d05: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t357;

    // 0x1410f8d15: movzx eax, bl
    *(bytes<0>*)<sym> = t358;
    *(bytes<0>*)<sym> = t359;

    // 0x1410f8d68: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t360;
    *(uint8_t*)0x7fff001fef2e = t361;
    *(uint8_t*)0x7fff001fef2d = t362;
    *(uint8_t*)0x7fff001fef2c = t363;
    *(uint8_t*)0x7fff001fef2b = t364;
    *(uint8_t*)0x7fff001fef2a = t365;
    *(uint8_t*)0x7fff001fef29 = t366;
    *(uint64_t*)0x7fff001fef28 = v7332;

    // 0x1410f8dc3: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v7463;

    // 0x1410f8e7e: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v7674;

    // 0x140445f73: call 0x14038d18e
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x40;
    *(uint8_t*)0x7fff001fee3a = 0x44;
    *(uint8_t*)0x7fff001fee39 = 0x5f;
    *(uint64_t*)0x7fff001fee38 = 0x140445f78;

    // 0x140445f80: call qword ptr [rsp + 8]
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x40;
    *(uint8_t*)0x7fff001feffa = 0x44;
    *(uint8_t*)0x7fff001feff9 = 0x5f;
    *(uint64_t*)0x7fff001feff8 = 0x140445f84;

    // 0x14014ff6f: push r14
    *(uint8_t*)0x7fff001feff7 = t367;
    *(uint8_t*)0x7fff001feff6 = t368;
    *(uint8_t*)0x7fff001feff5 = t369;
    *(uint8_t*)0x7fff001feff4 = t370;
    *(uint8_t*)0x7fff001feff3 = t371;
    *(uint8_t*)0x7fff001feff2 = t372;
    *(uint8_t*)0x7fff001feff1 = t373;
    *(uint64_t*)0x7fff001feff0 = v7913;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t374;
    *(uint8_t*)0x7fff001fefee = t375;
    *(uint8_t*)0x7fff001fefed = t376;
    *(uint8_t*)0x7fff001fefec = t377;
    *(uint8_t*)0x7fff001fefeb = t378;
    *(uint8_t*)0x7fff001fefea = t379;
    *(uint8_t*)0x7fff001fefe9 = t380;
    *(uint64_t*)0x7fff001fefe8 = v7921;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t381;
    *(uint8_t*)0x7fff001fefe6 = t382;
    *(uint8_t*)0x7fff001fefe5 = t383;
    *(uint8_t*)0x7fff001fefe4 = t384;
    *(uint8_t*)0x7fff001fefe3 = t385;
    *(uint8_t*)0x7fff001fefe2 = t386;
    *(uint8_t*)0x7fff001fefe1 = t387;
    *(uint64_t*)0x7fff001fefe0 = v7953;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t388;
    *(uint8_t*)0x7fff001fefde = t389;
    *(uint8_t*)0x7fff001fefdd = t390;
    *(uint8_t*)0x7fff001fefdc = t391;
    *(uint8_t*)0x7fff001fefdb = t392;
    *(uint8_t*)0x7fff001fefda = t393;
    *(uint8_t*)0x7fff001fefd9 = t394;
    *(uint64_t*)0x7fff001fefd8 = v7951;

    // 0x140150009: call r9
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x1;
    *(uint8_t*)0x7fff001fefab = 0x40;
    *(uint8_t*)0x7fff001fefaa = 0x15;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x14015000c;

    // 0x17d7a31d5cd24612: add byte ptr [rax], al
    *(uint8_t*)0x0 = t395;
    *(uint8_t*)0x0 = t395;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t396;
    *(uint8_t*)0x0 = t396;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t397;
    *(uint8_t*)0x0 = t397;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t398;
    *(uint8_t*)0x0 = t398;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t399;
    *(uint8_t*)0x0 = t399;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t400;
    *(uint8_t*)0x0 = t400;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t401;
    *(uint8_t*)0x0 = t401;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t402;
    *(uint8_t*)0x0 = t402;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t403;
    *(uint8_t*)0x0 = t403;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t404;
    *(uint8_t*)0x0 = t404;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t405;
    *(uint8_t*)0x0 = t405;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t406;
    *(uint8_t*)0x0 = t406;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t407;
    *(uint8_t*)0x0 = t407;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t408;
    *(uint8_t*)0x0 = t408;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t409;
    *(uint8_t*)0x0 = t409;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t410;
    *(uint8_t*)0x0 = t410;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t411;
    *(uint8_t*)0x0 = t411;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t412;
    *(uint8_t*)0x0 = t412;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t413;
    *(uint8_t*)0x0 = t413;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t414;
    *(uint8_t*)0x0 = t414;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t415;
    *(uint8_t*)0x0 = t415;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t416;
    *(uint8_t*)0x0 = t416;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t417;
    *(uint8_t*)0x0 = t417;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t418;
    *(uint8_t*)0x0 = t418;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t419;
    *(uint8_t*)0x0 = t419;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t420;
    *(uint8_t*)0x0 = t420;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t421;
    *(uint8_t*)0x0 = t421;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t422;
    *(uint8_t*)0x0 = t422;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t423;
    *(uint8_t*)0x0 = t423;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t424;
    *(uint8_t*)0x0 = t424;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t425;
    *(uint8_t*)0x0 = t425;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t426;
    *(uint8_t*)0x0 = t426;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t427;
    *(uint8_t*)0x0 = t427;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t428;
    *(uint8_t*)0x0 = t428;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t429;
    *(uint8_t*)0x0 = t429;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t430;
    *(uint8_t*)0x0 = t430;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t431;
    *(uint8_t*)0x0 = t431;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t432;
    *(uint8_t*)0x0 = t432;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t433;
    *(uint8_t*)0x0 = t433;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t434;
    *(uint8_t*)0x0 = t434;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t435;
    *(uint8_t*)0x0 = t435;

    // 0x17d7a31d5cd24664: add byte ptr [rax], al
    *(uint8_t*)0x0 = t436;
    *(uint8_t*)0x0 = t436;

    // 0x17d7a31d5cd24666: add byte ptr [rax], al
    *(uint8_t*)0x0 = t437;
    *(uint8_t*)0x0 = t437;
```
