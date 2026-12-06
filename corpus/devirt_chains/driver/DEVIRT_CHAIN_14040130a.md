# Devirtualized pseudocode — chain driver_14040130a

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x14040130a` |
| seed | `0x373f40ee4a53aec9` |
| insns_emulated | `4000` |
| expected_insns | `999` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x17d7a31d5cd25434` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1976 |
| raw mem_writes | 5862 |
| stmts after lifting | 4300 |
| constant-only writes before fold | 2568 |
| constant-only writes after fold  | 2568 |
| byte-stores coalesced | 219 |
| stmts killed by DCE | 1920 |
| CSE duplicate RHS avoided | 75 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 2.43 |

## Final register state (meta.final_regs)

```
   rax = 0x0
   rcx = 0x37f98f22f5e5fc55
   rdx = 0x0
   r12 = 0x600000000400
   r13 = 0x0
   rsp = 0x7fff001fefa8
   rip = 0x17d7a31d5cd25436
```

## CSE common sub-expressions

```
    t1 = (v2865 + v2857)
    t2 = (v2867 - v2792)
    t3 = (v2931 - v2896)
    t4 = (v2951 + v2896)
    t5 = (v3817 ^ v3815)
    t6 = (v3821 * v3815)
    t7 = (v3832 >> 0x3c)
    t8 = (v3841 >> 0x20)
    t9 = (v3843 >> (zext<64>(extract<7:0>(v3834)) & 0x3f))
   t10 = (v3859 ^ v3857)
   t11 = (v3861 * v3857)
   t12 = (v3872 >> 0x3c)
   t13 = (v3881 >> 0x20)
   t14 = (v3883 >> (zext<64>(extract<7:0>(v3874)) & 0x3f))
   t15 = (v3850 ^ v3828)
   t16 = (v3897 * v3815)
   t17 = (v3890 ^ v3868)
   t18 = (v3908 * v3857)
   t19 = (v3915 ^ v3904)
   t20 = (v3926 ^ v3919)
   t21 = (v3937 ^ v3935)
   t22 = (v3939 * v3935)
   t23 = (v3950 >> 0x3c)
   t24 = (v3959 >> 0x20)
   t25 = (v3961 >> (zext<64>(extract<7:0>(v3952)) & 0x3f))
   t26 = (v3968 ^ v3946)
   t27 = (v3975 * v3935)
   t28 = (v3982 ^ v3904)
   t29 = (v3993 ^ v3986)
   t30 = (v3995 | v3928)
   t31 = concat(0x0, ((v4045 == 1) ? 0x1 : 0x0))
   t32 = (v4051 ^ v4049)
   t33 = (v4064 * v4049)
   t34 = (v4075 >> 0x3c)
   t35 = (v4084 >> 0x20)
   t36 = (v4086 >> (zext<64>(extract<7:0>(v4077)) & 0x3f))
   t37 = (v4093 ^ v4071)
   t38 = (v4100 * v4049)
   t39 = (v4107 ^ v3904)
   t40 = concat(0x0, ((v4133 == 1) ? 0x1 : 0x0))
   t41 = (v4161 ^ v4159)
   t42 = (v4163 * v4159)
   t43 = (v4174 >> 0x3c)
   t44 = (v4183 >> 0x20)
   t45 = (v4185 >> (zext<64>(extract<7:0>(v4176)) & 0x3f))
   t46 = (v4192 ^ v4170)
   t47 = (v4199 * v4159)
   t48 = (v4206 ^ v3904)
   t49 = (v4210 - v3809)
   t50 = (v4257 + v4236)
   t51 = (v5690 ^ v5686)
   t52 = (v5692 * v5686)
   t53 = (v5703 >> 0x3c)
   t54 = (v5712 >> 0x20)
   t55 = (v5714 >> (zext<64>(extract<7:0>(v5705)) & 0x3f))
   t56 = (v5721 ^ v5699)
   t57 = (v5738 * v5686)
   t58 = (v5751 ^ v5749)
   t59 = (v5753 * v5749)
   t60 = (v5764 >> 0x3c)
   t61 = (v5773 >> 0x20)
   t62 = (v5775 >> (zext<64>(extract<7:0>(v5766)) & 0x3f))
   t63 = (v5782 ^ v5760)
   t64 = (v5789 * v5749)
   t65 = (v5745 ^ v5796)
   t66 = (v5809 ^ v5807)
   t67 = (v5811 * v5807)
   t68 = (v5822 >> 0x3c)
   t69 = (v5831 >> 0x20)
   t70 = (v5833 >> (zext<64>(extract<7:0>(v5824)) & 0x3f))
   t71 = (v5847 ^ v5800)
   t72 = (v5840 ^ v5818)
   t73 = (v5856 * v5807)
   t74 = (v5863 ^ v5796)
   t75 = (v5874 ^ v5867)
   t76 = (v5876 | v5849)
   t77 = concat(0x0, ((v5920 == 1) ? 0x1 : 0x0))
   t78 = (v5926 ^ v5924)
   t79 = (v5928 * v5924)
   t80 = (v5939 >> 0x3c)
   t81 = (v5948 >> 0x20)
   t82 = (v5950 >> (zext<64>(extract<7:0>(v5941)) & 0x3f))
   t83 = (v5957 ^ v5935)
   t84 = (v5971 * v5924)
   t85 = (v5978 ^ v5796)
   t86 = concat(0x0, ((v6004 == 1) ? 0x1 : 0x0))
   t87 = (v6012 ^ v6010)
   t88 = (v6014 * v6010)
   t89 = (v6025 >> 0x3c)
   t90 = (v6034 >> 0x20)
   t91 = (v6036 >> (zext<64>(extract<7:0>(v6027)) & 0x3f))
   t92 = (v6043 ^ v6021)
   t93 = (v6059 * v6010)
   t94 = (v6066 ^ v5796)
   t95 = (v6070 - v3809)
   t96 = (v6109 + v6101)
   t97 = (v6267 - v6250)
   t98 = (v6188 - v6291)
   t99 = (v6399 - v6401)
  t100 = (v6403 + v6392)
  t101 = (v6419 - v6401)
  t102 = (v6443 + v6435)
  t103 = (v6453 + v6463)
  t104 = (v6455 - v6463)
  t105 = zext<?>(v6526)
  t106 = zext<?>(v6534)
  t107 = zext<?>(v6558)
  t108 = (v6573 >> 0x15)
  t109 = zext<?>(v6600)
  t110 = zext<?>(v6603)
  t111 = concat(0x0, (((~(v6620) & ~(v6624)) == 1) ? 0x1 : 0x0))
  t112 = concat(0x0, (((~(v6637) & ~(v6641)) == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v6652)
  t114 = zext<?>(v6661)
  t115 = zext<?>(v6666)
  t116 = zext<?>(v6675)
  t117 = (v6676 << 0x15)
  t118 = zext<?>(v6700)
  t119 = zext<?>(v6708)
  t120 = (v6754 >> 0x2a)
  t121 = zext<?>(v6774)
  t122 = zext<?>(v6777)
  t123 = concat(0x0, (((~(v6794) & ~(v6798)) == 1) ? 0x1 : 0x0))
  t124 = zext<?>(v6811)
  t125 = concat(0x0, ((v6832 == 1) ? 0x1 : 0x0))
  t126 = zext<?>(v6836)
  t127 = zext<?>(v6839)
  t128 = zext<?>(v6847)
  t129 = concat(0x0, (((~(v6864) & ~(v6868)) == 1) ? 0x1 : 0x0))
  t130 = zext<?>(v6872)
  t131 = zext<?>(v6875)
  t132 = zext<?>(v6884)
  t133 = concat(0x0, ((v6905 == 1) ? 0x1 : 0x0))
  t134 = (v6909 & v6693)
  t135 = zext<?>(v6918)
  t136 = zext<?>(v6921)
  t137 = zext<?>(v6929)
  t138 = zext<?>(v6937)
  t139 = zext<?>(v6948)
  t140 = zext<?>(v6956)
  t141 = zext<?>(v6965)
  t142 = zext<?>(v6974)
  t143 = (v6966 << 0x2a)
  t144 = (v6911 | v6982)
  t145 = (v5688 >> 0x3f)
  t146 = zext<?>(v7012)
  t147 = concat(extract<63:8>(v7013), extract<7:0>(v7005))
  t148 = concat(extract<63:8>(v7022), (extract<7:0>(v7022) ^ extract<7:0>(v7005)))
  t149 = concat(0x0, (((v6832 == 1) ? 0x1 : 0x0) & v6808))
  t150 = concat(0x0, ((((~(v6794) & ~(v6798)) == 1) ? 0x1 : 0x0) | (((v6832 == 1) ? 0x1 : 0x0) & v6808)))
  t151 = zext<?>(v7079)
  t152 = concat(0xc422496beb1111, ((v7093 == 1) ? 0x1 : 0x0))
  t153 = concat(0xc422496beb1111, (((v7093 == 1) ? 0x1 : 0x0) & ((((~(v6794) & ~(v6798)) == 1) ? 0x1 : 0x0) | (((v6832 == 1) ? 0x1 : 0x0) & v6808))))
  t154 = concat(0xc422496beb1111, ((((v7093 == 1) ? 0x1 : 0x0) & ((((~(v6794) & ~(v6798)) == 1) ? 0x1 : 0x0) | (((v6832 == 1) ? 0x1 : 0x0) & v6808))) | (((~(v7038) & ~(v7042)) == 1) ? 0x1 : 0x0)))
  t155 = concat(0xc422496beb1111, (((((v7093 == 1) ? 0x1 : 0x0) & ((((~(v6794) & ~(v6798)) == 1) ? 0x1 : 0x0) | (((v6832 == 1) ? 0x1 : 0x0) & v6808))) | (((~(v7038) & ~(v7042)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7022) ^ extract<7:0>(v7005))))
  t156 = concat(extract<63:8>(v7154), (((~(v7120) & ~(v7124)) == 1) ? 0x1 : 0x0))
  t157 = concat(0x0, (((v6905 == 1) ? 0x1 : 0x0) & v6649))
  t158 = concat(0x0, ((((~(v6864) & ~(v6868)) == 1) ? 0x1 : 0x0) | (((v6905 == 1) ? 0x1 : 0x0) & v6649)))
  t159 = zext<?>(v7183)
  t160 = zext<?>(v7192)
  t161 = concat(0x0, ((v7206 == 1) ? 0x1 : 0x0))
  t162 = concat(0x0, (((v7206 == 1) ? 0x1 : 0x0) & ((((~(v6864) & ~(v6868)) == 1) ? 0x1 : 0x0) | (((v6905 == 1) ? 0x1 : 0x0) & v6649))))
  t163 = concat(0x0, ((((v7206 == 1) ? 0x1 : 0x0) & ((((~(v6864) & ~(v6868)) == 1) ? 0x1 : 0x0) | (((v6905 == 1) ? 0x1 : 0x0) & v6649))) | (((~(v7120) & ~(v7124)) == 1) ? 0x1 : 0x0)))
  t164 = concat(0x0, (((((v7206 == 1) ? 0x1 : 0x0) & ((((~(v6864) & ~(v6868)) == 1) ? 0x1 : 0x0) | (((v6905 == 1) ? 0x1 : 0x0) & v6649))) | (((~(v7120) & ~(v7124)) == 1) ? 0x1 : 0x0)) ^ (((((v7093 == 1) ? 0x1 : 0x0) & ((((~(v6794) & ~(v6798)) == 1) ? 0x1 : 0x0) | (((v6832 == 1) ? 0x1 : 0x0) & v6808))) | (((~(v7038) & ~(v7042)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7022) ^ extract<7:0>(v7005)))))
  t165 = zext<?>(v7232)
  t166 = (v7233 << 0x3f)
  t167 = ((extract<0:0>((v6989 >> 0x3f)) == 0) ? v6989 : (v6989 & (v6989 - 0x8000000000000000)))
  t168 = (v7243 | v7235)
  t169 = (v7252 - v7245)
  t170 = -(v7245)
  t171 = (v7282 + v7308)
  t172 = (v7298 - v7308)
  t173 = (v7484 - v7553)
  t174 = (v8976 + v8968)
  t175 = (v8978 - v8903)
  t176 = (v9928 ^ v9926)
  t177 = (v9932 * v9926)
  t178 = (v9943 >> 0x3c)
  t179 = (v9952 >> 0x20)
  t180 = (v9954 >> (zext<64>(extract<7:0>(v9945)) & 0x3f))
  t181 = (v9970 ^ v9968)
  t182 = (v9972 * v9968)
  t183 = (v9983 >> 0x3c)
  t184 = (v9992 >> 0x20)
  t185 = (v9994 >> (zext<64>(extract<7:0>(v9985)) & 0x3f))
  t186 = (v9961 ^ v9939)
  t187 = (v10008 * v9926)
  t188 = (v10001 ^ v9979)
  t189 = (v10019 * v9968)
  t190 = (v10026 ^ v10015)
  t191 = (v10037 ^ v10030)
  t192 = (v10048 ^ v10046)
  t193 = (v10050 * v10046)
  t194 = (v10061 >> 0x3c)
  t195 = (v10070 >> 0x20)
  t196 = (v10072 >> (zext<64>(extract<7:0>(v10063)) & 0x3f))
  t197 = (v10079 ^ v10057)
  t198 = (v10086 * v10046)
  t199 = (v10093 ^ v10015)
  t200 = (v10104 ^ v10097)
  t201 = (v10106 | v10039)
  t202 = concat(0x0, ((v10156 == 1) ? 0x1 : 0x0))
  t203 = (v10162 ^ v10160)
  t204 = (v10175 * v10160)
  t205 = (v10186 >> 0x3c)
  t206 = (v10195 >> 0x20)
  t207 = (v10197 >> (zext<64>(extract<7:0>(v10188)) & 0x3f))
  t208 = (v10204 ^ v10182)
  t209 = (v10211 * v10160)
  t210 = (v10218 ^ v10015)
  t211 = concat(0x0, ((v10244 == 1) ? 0x1 : 0x0))
  t212 = (v10272 ^ v10270)
  t213 = (v10274 * v10270)
  t214 = (v10285 >> 0x3c)
  t215 = (v10294 >> 0x20)
  t216 = (v10296 >> (zext<64>(extract<7:0>(v10287)) & 0x3f))
  t217 = (v10303 ^ v10281)
  t218 = (v10310 * v10270)
  t219 = (v10317 ^ v10015)
  t220 = (v10368 + v10347)
  t221 = (v11801 ^ v11797)
  t222 = (v11803 * v11797)
  t223 = (v11814 >> 0x3c)
  t224 = (v11823 >> 0x20)
  t225 = (v11825 >> (zext<64>(extract<7:0>(v11816)) & 0x3f))
  t226 = (v11832 ^ v11810)
  t227 = (v11849 * v11797)
  t228 = (v11862 ^ v11860)
  t229 = (v11864 * v11860)
  t230 = (v11875 >> 0x3c)
  t231 = (v11884 >> 0x20)
  t232 = (v11886 >> (zext<64>(extract<7:0>(v11877)) & 0x3f))
  t233 = (v11893 ^ v11871)
  t234 = (v11900 * v11860)
  t235 = (v11856 ^ v11907)
  t236 = (v11920 ^ v11918)
  t237 = (v11922 * v11918)
  t238 = (v11933 >> 0x3c)
  t239 = (v11942 >> 0x20)
  t240 = (v11944 >> (zext<64>(extract<7:0>(v11935)) & 0x3f))
  t241 = (v11958 ^ v11911)
  t242 = (v11951 ^ v11929)
  t243 = (v11967 * v11918)
  t244 = (v11974 ^ v11907)
  t245 = (v11985 ^ v11978)
  t246 = (v11987 | v11960)
  t247 = concat(0x0, ((v12031 == 1) ? 0x1 : 0x0))
  t248 = (v12037 ^ v12035)
  t249 = (v12039 * v12035)
  t250 = (v12050 >> 0x3c)
  t251 = (v12059 >> 0x20)
  t252 = (v12061 >> (zext<64>(extract<7:0>(v12052)) & 0x3f))
  t253 = (v12068 ^ v12046)
  t254 = (v12082 * v12035)
  t255 = (v12089 ^ v11907)
  t256 = concat(0x0, ((v12115 == 1) ? 0x1 : 0x0))
  t257 = (v12123 ^ v12121)
  t258 = (v12125 * v12121)
  t259 = (v12136 >> 0x3c)
  t260 = (v12145 >> 0x20)
  t261 = (v12147 >> (zext<64>(extract<7:0>(v12138)) & 0x3f))
  t262 = (v12154 ^ v12132)
  t263 = (v12170 * v12121)
  t264 = (v12177 ^ v11907)
  t265 = (v12220 + v12212)
  t266 = (v12510 - v12512)
  t267 = (v12514 + v12503)
  t268 = (v12530 - v12512)
  t269 = (v12554 + v12546)
  t270 = zext<?>(v12637)
  t271 = zext<?>(v12645)
  t272 = zext<?>(v12669)
  t273 = (v12684 >> 0x15)
  t274 = zext<?>(v12711)
  t275 = zext<?>(v12714)
  t276 = concat(0x0, (((~(v12731) & ~(v12735)) == 1) ? 0x1 : 0x0))
  t277 = concat(0x0, (((~(v12748) & ~(v12752)) == 1) ? 0x1 : 0x0))
  t278 = zext<?>(v12763)
  t279 = zext<?>(v12772)
  t280 = zext<?>(v12777)
  t281 = zext<?>(v12786)
  t282 = (v12787 << 0x15)
  t283 = zext<?>(v12811)
  t284 = zext<?>(v12819)
  t285 = (v12865 >> 0x2a)
  t286 = zext<?>(v12885)
  t287 = zext<?>(v12888)
  t288 = concat(0x0, (((~(v12905) & ~(v12909)) == 1) ? 0x1 : 0x0))
  t289 = zext<?>(v12922)
  t290 = concat(0x0, ((v12943 == 1) ? 0x1 : 0x0))
  t291 = zext<?>(v12947)
  t292 = zext<?>(v12950)
  t293 = zext<?>(v12958)
  t294 = concat(0x0, (((~(v12975) & ~(v12979)) == 1) ? 0x1 : 0x0))
  t295 = zext<?>(v12983)
  t296 = zext<?>(v12986)
  t297 = zext<?>(v12995)
  t298 = concat(0x0, ((v13016 == 1) ? 0x1 : 0x0))
  t299 = (v13020 & v12804)
  t300 = zext<?>(v13029)
  t301 = zext<?>(v13032)
  t302 = zext<?>(v13040)
  t303 = zext<?>(v13048)
  t304 = zext<?>(v13059)
  t305 = zext<?>(v13067)
  t306 = zext<?>(v13076)
  t307 = zext<?>(v13085)
  t308 = (v13077 << 0x2a)
  t309 = (v13022 | v13093)
  t310 = (v11799 >> 0x3f)
  t311 = zext<?>(v13123)
  t312 = concat(extract<63:8>(v13124), extract<7:0>(v13116))
  t313 = concat(extract<63:8>(v13133), (extract<7:0>(v13133) ^ extract<7:0>(v13116)))
  t314 = concat(0x0, (((v12943 == 1) ? 0x1 : 0x0) & v12919))
  t315 = concat(0x0, ((((~(v12905) & ~(v12909)) == 1) ? 0x1 : 0x0) | (((v12943 == 1) ? 0x1 : 0x0) & v12919)))
  t316 = zext<?>(v13190)
  t317 = concat(0xc422496beb1111, ((v13204 == 1) ? 0x1 : 0x0))
  t318 = concat(0xc422496beb1111, (((v13204 == 1) ? 0x1 : 0x0) & ((((~(v12905) & ~(v12909)) == 1) ? 0x1 : 0x0) | (((v12943 == 1) ? 0x1 : 0x0) & v12919))))
  t319 = concat(0xc422496beb1111, ((((v13204 == 1) ? 0x1 : 0x0) & ((((~(v12905) & ~(v12909)) == 1) ? 0x1 : 0x0) | (((v12943 == 1) ? 0x1 : 0x0) & v12919))) | (((~(v13149) & ~(v13153)) == 1) ? 0x1 : 0x0)))
  t320 = concat(0xc422496beb1111, (((((v13204 == 1) ? 0x1 : 0x0) & ((((~(v12905) & ~(v12909)) == 1) ? 0x1 : 0x0) | (((v12943 == 1) ? 0x1 : 0x0) & v12919))) | (((~(v13149) & ~(v13153)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v13133) ^ extract<7:0>(v13116))))
  t321 = concat(extract<63:8>(v13265), (((~(v13231) & ~(v13235)) == 1) ? 0x1 : 0x0))
  t322 = concat(0x0, (((v13016 == 1) ? 0x1 : 0x0) & v12760))
  t323 = concat(0x0, ((((~(v12975) & ~(v12979)) == 1) ? 0x1 : 0x0) | (((v13016 == 1) ? 0x1 : 0x0) & v12760)))
  t324 = zext<?>(v13294)
  t325 = zext<?>(v13303)
  t326 = concat(0x0, ((v13317 == 1) ? 0x1 : 0x0))
  t327 = concat(0x0, (((v13317 == 1) ? 0x1 : 0x0) & ((((~(v12975) & ~(v12979)) == 1) ? 0x1 : 0x0) | (((v13016 == 1) ? 0x1 : 0x0) & v12760))))
  t328 = concat(0x0, ((((v13317 == 1) ? 0x1 : 0x0) & ((((~(v12975) & ~(v12979)) == 1) ? 0x1 : 0x0) | (((v13016 == 1) ? 0x1 : 0x0) & v12760))) | (((~(v13231) & ~(v13235)) == 1) ? 0x1 : 0x0)))
  t329 = concat(0x0, (((((v13317 == 1) ? 0x1 : 0x0) & ((((~(v12975) & ~(v12979)) == 1) ? 0x1 : 0x0) | (((v13016 == 1) ? 0x1 : 0x0) & v12760))) | (((~(v13231) & ~(v13235)) == 1) ? 0x1 : 0x0)) ^ (((((v13204 == 1) ? 0x1 : 0x0) & ((((~(v12905) & ~(v12909)) == 1) ? 0x1 : 0x0) | (((v12943 == 1) ? 0x1 : 0x0) & v12919))) | (((~(v13149) & ~(v13153)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v13133) ^ extract<7:0>(v13116)))))
  t330 = zext<?>(v13343)
  t331 = (v13344 << 0x3f)
  t332 = ((extract<0:0>((v13100 >> 0x3f)) == 0) ? v13100 : (v13100 & (v13100 - 0x8000000000000000)))
  t333 = (v13354 | v13346)
  t334 = (v13363 - v13356)
  t335 = -(v13356)
  t336 = (v14152 * v14150)
  t337 = (v14158 >> 0x20)
  t338 = (v14167 >> 0x3c)
  t339 = (v14160 >> (zext<64>(extract<7:0>(v14169)) & 0x3f))
  t340 = (v14176 ^ v14154)
  t341 = (v14185 * v14150)
  t342 = (v14192 ^ v14146)
  t343 = (v14217 * v14196)
  t344 = -(v14219)
  t345 = (v14235 * v14196)
  t346 = (v14241 ^ v14146)
  t347 = (v14243 ^ v14237)
  t348 = (v14257 * v14196)
  t349 = (v14263 - v14259)
  t350 = extract<63:56>(v2048)
  t351 = extract<55:48>(v2048)
  t352 = extract<47:40>(v2048)
  t353 = extract<39:32>(v2048)
  t354 = extract<31:24>(v2048)
  t355 = extract<23:16>(v2048)
  t356 = extract<15:8>(v2048)
  t357 = extract<63:56>(v2050)
  t358 = extract<55:48>(v2050)
  t359 = extract<47:40>(v2050)
  t360 = extract<39:32>(v2050)
  t361 = extract<31:24>(v2050)
  t362 = extract<23:16>(v2050)
  t363 = extract<15:8>(v2050)
  t364 = extract<63:56>(v2054)
  t365 = extract<55:48>(v2054)
  t366 = extract<47:40>(v2054)
  t367 = extract<39:32>(v2054)
  t368 = extract<31:24>(v2054)
  t369 = extract<23:16>(v2054)
  t370 = extract<15:8>(v2054)
  t371 = extract<63:56>(v2058)
  t372 = extract<55:48>(v2058)
  t373 = extract<47:40>(v2058)
  t374 = extract<39:32>(v2058)
  t375 = extract<31:24>(v2058)
  t376 = extract<23:16>(v2058)
  t377 = extract<15:8>(v2058)
  t378 = extract<63:56>(v2056)
  t379 = extract<55:48>(v2056)
  t380 = extract<47:40>(v2056)
  t381 = extract<39:32>(v2056)
  t382 = extract<31:24>(v2056)
  t383 = extract<23:16>(v2056)
  t384 = extract<15:8>(v2056)
  t385 = extract<63:56>(v2051)
  t386 = extract<55:48>(v2051)
  t387 = extract<47:40>(v2051)
  t388 = extract<39:32>(v2051)
  t389 = extract<31:24>(v2051)
  t390 = extract<23:16>(v2051)
  t391 = extract<15:8>(v2051)
  t392 = extract<63:56>(v2053)
  t393 = extract<55:48>(v2053)
  t394 = extract<47:40>(v2053)
  t395 = extract<39:32>(v2053)
  t396 = extract<31:24>(v2053)
  t397 = extract<23:16>(v2053)
  t398 = extract<15:8>(v2053)
  t399 = extract<63:56>(v2055)
  t400 = extract<55:48>(v2055)
  t401 = extract<47:40>(v2055)
  t402 = extract<39:32>(v2055)
  t403 = extract<31:24>(v2055)
  t404 = extract<23:16>(v2055)
  t405 = extract<15:8>(v2055)
  t406 = extract<63:56>(v2057)
  t407 = extract<55:48>(v2057)
  t408 = extract<47:40>(v2057)
  t409 = extract<39:32>(v2057)
  t410 = extract<31:24>(v2057)
  t411 = extract<23:16>(v2057)
  t412 = extract<15:8>(v2057)
  t413 = extract<63:56>(v2403)
  t414 = extract<55:48>(v2403)
  t415 = extract<47:40>(v2403)
  t416 = extract<39:32>(v2403)
  t417 = extract<31:24>(v2403)
  t418 = extract<23:16>(v2403)
  t419 = extract<15:8>(v2403)
  t420 = extract<63:56>(v2059)
  t421 = extract<55:48>(v2059)
  t422 = extract<47:40>(v2059)
  t423 = extract<39:32>(v2059)
  t424 = extract<31:24>(v2059)
  t425 = extract<23:16>(v2059)
  t426 = extract<15:8>(v2059)
  t427 = extract<63:56>(v2049)
  t428 = extract<55:48>(v2049)
  t429 = extract<47:40>(v2049)
  t430 = extract<39:32>(v2049)
  t431 = extract<31:24>(v2049)
  t432 = extract<23:16>(v2049)
  t433 = extract<15:8>(v2049)
  t434 = extract<63:56>(v2967)
  t435 = extract<55:48>(v2967)
  t436 = extract<47:40>(v2967)
  t437 = extract<39:32>(v2967)
  t438 = extract<31:24>(v2967)
  t439 = extract<23:16>(v2967)
  t440 = extract<15:8>(v2967)
  t441 = extract<63:56>(v3819)
  t442 = extract<55:48>(v3819)
  t443 = extract<47:40>(v3819)
  t444 = extract<39:32>(v3819)
  t445 = extract<31:24>(v3819)
  t446 = extract<23:16>(v3819)
  t447 = extract<15:8>(v3819)
  t448 = (v4118 - v4125)
  t449 = extract<63:56>(v5488)
  t450 = extract<55:48>(v5488)
  t451 = extract<47:40>(v5488)
  t452 = extract<39:32>(v5488)
  t453 = extract<31:24>(v5488)
  t454 = extract<23:16>(v5488)
  t455 = extract<15:8>(v5488)
  t456 = extract<63:56>(v5501)
  t457 = extract<55:48>(v5501)
  t458 = extract<47:40>(v5501)
  t459 = extract<39:32>(v5501)
  t460 = extract<31:24>(v5501)
  t461 = extract<23:16>(v5501)
  t462 = extract<15:8>(v5501)
  t463 = extract<63:56>(v5514)
  t464 = extract<55:48>(v5514)
  t465 = extract<47:40>(v5514)
  t466 = extract<39:32>(v5514)
  t467 = extract<31:24>(v5514)
  t468 = extract<23:16>(v5514)
  t469 = extract<15:8>(v5514)
  t470 = extract<63:56>(v5529)
  t471 = extract<55:48>(v5529)
  t472 = extract<47:40>(v5529)
  t473 = extract<39:32>(v5529)
  t474 = extract<31:24>(v5529)
  t475 = extract<23:16>(v5529)
  t476 = extract<15:8>(v5529)
  t477 = (v5982 - v5989)
  t478 = extract<63:56>(v6505)
  t479 = extract<55:48>(v6505)
  t480 = extract<47:40>(v6505)
  t481 = extract<39:32>(v6505)
  t482 = extract<31:24>(v6505)
  t483 = extract<23:16>(v6505)
  t484 = extract<15:8>(v6505)
  t485 = extract<31:0>(v5688)
  t486 = (v6534 & 0x1fffff)
  t487 = extract<31:0>(v6575)
  t488 = -(v6558)
  t489 = extract<31:0>(v6643)
  t490 = (v6600 + extract<31:0>(v6626))
  t491 = extract<31:0>(v6626)
  t492 = (v6652 - v6603)
  t493 = (v6666 - extract<31:0>(v6643))
  t494 = (v6652 & 0x1fffff)
  t495 = (v6675 & 0x1fffff)
  t496 = extract<63:56>(v6756)
  t497 = extract<55:48>(v6756)
  t498 = extract<47:40>(v6756)
  t499 = extract<39:32>(v6756)
  t500 = extract<31:24>(v6756)
  t501 = extract<23:16>(v6756)
  t502 = extract<15:8>(v6756)
  t503 = extract<31:0>(v6756)
  t504 = -(v6700)
  t505 = (((~(v6620) & ~(v6624)) == 1) ? 0x1 : 0x0)
  t506 = (extract<31:0>(v6575) + v6661)
  t507 = (v6811 & 0x1fffff)
  t508 = extract<31:0>(v6834)
  t509 = (v6836 & v6661)
  t510 = (v6839 | extract<31:0>(v6800))
  t511 = (v6708 - v6700)
  t512 = (v6603 + v6872)
  t513 = -(v6875)
  t514 = (v6884 & 0x1fffff)
  t515 = extract<31:0>(v6907)
  t516 = (v6918 & v6872)
  t517 = (v6921 | extract<31:0>(v6870))
  t518 = (v6774 + v6847)
  t519 = (v6937 & 0x1fffff)
  t520 = (v6937 - v6777)
  t521 = (v6956 - v6929)
  t522 = (0x1fffff & v6965)
  t523 = extract<31:0>(v7005)
  t524 = -(v6948)
  t525 = (v6847 + extract<31:0>(v6756))
  t526 = (v7079 & 0x1fffff)
  t527 = (v6974 - v6948)
  t528 = extract<63:56>(v7154)
  t529 = extract<55:48>(v7154)
  t530 = extract<47:40>(v7154)
  t531 = extract<39:32>(v7154)
  t532 = extract<31:24>(v7154)
  t533 = extract<23:16>(v7154)
  t534 = extract<15:8>(v7154)
  t535 = (v6929 + v6777)
  t536 = -(v7183)
  t537 = (v7192 & 0x1fffff)
  t538 = (((((v7206 == 1) ? 0x1 : 0x0) & ((((~(v6864) & ~(v6868)) == 1) ? 0x1 : 0x0) | (((v6905 == 1) ? 0x1 : 0x0) & v6649))) | (((~(v7120) & ~(v7124)) == 1) ? 0x1 : 0x0)) ^ (((((v7093 == 1) ? 0x1 : 0x0) & ((((~(v6794) & ~(v6798)) == 1) ? 0x1 : 0x0) | (((v6832 == 1) ? 0x1 : 0x0) & v6808))) | (((~(v7038) & ~(v7042)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v7022) ^ extract<7:0>(v7005))))
  t539 = zext<?>(v7231)
  t540 = extract<63:56>(v7332)
  t541 = extract<55:48>(v7332)
  t542 = extract<47:40>(v7332)
  t543 = extract<39:32>(v7332)
  t544 = extract<31:24>(v7332)
  t545 = extract<23:16>(v7332)
  t546 = extract<15:8>(v7332)
  t547 = extract<63:56>(v7937)
  t548 = extract<55:48>(v7937)
  t549 = extract<47:40>(v7937)
  t550 = extract<39:32>(v7937)
  t551 = extract<31:24>(v7937)
  t552 = extract<23:16>(v7937)
  t553 = extract<15:8>(v7937)
  t554 = extract<63:56>(v7913)
  t555 = extract<55:48>(v7913)
  t556 = extract<47:40>(v7913)
  t557 = extract<39:32>(v7913)
  t558 = extract<31:24>(v7913)
  t559 = extract<23:16>(v7913)
  t560 = extract<15:8>(v7913)
  t561 = extract<63:56>(v7935)
  t562 = extract<55:48>(v7935)
  t563 = extract<47:40>(v7935)
  t564 = extract<39:32>(v7935)
  t565 = extract<31:24>(v7935)
  t566 = extract<23:16>(v7935)
  t567 = extract<15:8>(v7935)
  t568 = extract<63:56>(v7921)
  t569 = extract<55:48>(v7921)
  t570 = extract<47:40>(v7921)
  t571 = extract<39:32>(v7921)
  t572 = extract<31:24>(v7921)
  t573 = extract<23:16>(v7921)
  t574 = extract<15:8>(v7921)
  t575 = extract<63:56>(v7953)
  t576 = extract<55:48>(v7953)
  t577 = extract<47:40>(v7953)
  t578 = extract<39:32>(v7953)
  t579 = extract<31:24>(v7953)
  t580 = extract<23:16>(v7953)
  t581 = extract<15:8>(v7953)
  t582 = extract<63:56>(v7943)
  t583 = extract<55:48>(v7943)
  t584 = extract<47:40>(v7943)
  t585 = extract<39:32>(v7943)
  t586 = extract<31:24>(v7943)
  t587 = extract<23:16>(v7943)
  t588 = extract<15:8>(v7943)
  t589 = extract<63:56>(v7951)
  t590 = extract<55:48>(v7951)
  t591 = extract<47:40>(v7951)
  t592 = extract<39:32>(v7951)
  t593 = extract<31:24>(v7951)
  t594 = extract<23:16>(v7951)
  t595 = extract<15:8>(v7951)
  t596 = extract<63:56>(v7907)
  t597 = extract<55:48>(v7907)
  t598 = extract<47:40>(v7907)
  t599 = extract<39:32>(v7907)
  t600 = extract<31:24>(v7907)
  t601 = extract<23:16>(v7907)
  t602 = extract<15:8>(v7907)
  t603 = extract<63:56>(v8163)
  t604 = extract<55:48>(v8163)
  t605 = extract<47:40>(v8163)
  t606 = extract<39:32>(v8163)
  t607 = extract<31:24>(v8163)
  t608 = extract<23:16>(v8163)
  t609 = extract<15:8>(v8163)
  t610 = extract<63:56>(v8154)
  t611 = extract<55:48>(v8154)
  t612 = extract<47:40>(v8154)
  t613 = extract<39:32>(v8154)
  t614 = extract<31:24>(v8154)
  t615 = extract<23:16>(v8154)
  t616 = extract<15:8>(v8154)
  t617 = extract<63:56>(v8145)
  t618 = extract<55:48>(v8145)
  t619 = extract<47:40>(v8145)
  t620 = extract<39:32>(v8145)
  t621 = extract<31:24>(v8145)
  t622 = extract<23:16>(v8145)
  t623 = extract<15:8>(v8145)
  t624 = extract<63:56>(v7931)
  t625 = extract<55:48>(v7931)
  t626 = extract<47:40>(v7931)
  t627 = extract<39:32>(v7931)
  t628 = extract<31:24>(v7931)
  t629 = extract<23:16>(v7931)
  t630 = extract<15:8>(v7931)
  t631 = extract<63:56>(v8160)
  t632 = extract<55:48>(v8160)
  t633 = extract<47:40>(v8160)
  t634 = extract<39:32>(v8160)
  t635 = extract<31:24>(v8160)
  t636 = extract<23:16>(v8160)
  t637 = extract<15:8>(v8160)
  t638 = extract<63:56>(v8166)
  t639 = extract<55:48>(v8166)
  t640 = extract<47:40>(v8166)
  t641 = extract<39:32>(v8166)
  t642 = extract<31:24>(v8166)
  t643 = extract<23:16>(v8166)
  t644 = extract<15:8>(v8166)
  t645 = extract<63:56>(v8148)
  t646 = extract<55:48>(v8148)
  t647 = extract<47:40>(v8148)
  t648 = extract<39:32>(v8148)
  t649 = extract<31:24>(v8148)
  t650 = extract<23:16>(v8148)
  t651 = extract<15:8>(v8148)
  t652 = extract<63:56>(v8514)
  t653 = extract<55:48>(v8514)
  t654 = extract<47:40>(v8514)
  t655 = extract<39:32>(v8514)
  t656 = extract<31:24>(v8514)
  t657 = extract<23:16>(v8514)
  t658 = extract<15:8>(v8514)
  t659 = extract<63:56>(v8151)
  t660 = extract<55:48>(v8151)
  t661 = extract<47:40>(v8151)
  t662 = extract<39:32>(v8151)
  t663 = extract<31:24>(v8151)
  t664 = extract<23:16>(v8151)
  t665 = extract<15:8>(v8151)
  t666 = extract<63:56>(v9930)
  t667 = extract<55:48>(v9930)
  t668 = extract<47:40>(v9930)
  t669 = extract<39:32>(v9930)
  t670 = extract<31:24>(v9930)
  t671 = extract<23:16>(v9930)
  t672 = extract<15:8>(v9930)
  t673 = (v10229 - v10236)
  t674 = extract<63:56>(v11599)
  t675 = extract<55:48>(v11599)
  t676 = extract<47:40>(v11599)
  t677 = extract<39:32>(v11599)
  t678 = extract<31:24>(v11599)
  t679 = extract<23:16>(v11599)
  t680 = extract<15:8>(v11599)
  t681 = extract<63:56>(v11612)
  t682 = extract<55:48>(v11612)
  t683 = extract<47:40>(v11612)
  t684 = extract<39:32>(v11612)
  t685 = extract<31:24>(v11612)
  t686 = extract<23:16>(v11612)
  t687 = extract<15:8>(v11612)
  t688 = extract<63:56>(v11625)
  t689 = extract<55:48>(v11625)
  t690 = extract<47:40>(v11625)
  t691 = extract<39:32>(v11625)
  t692 = extract<31:24>(v11625)
  t693 = extract<23:16>(v11625)
  t694 = extract<15:8>(v11625)
  t695 = (v12093 - v12100)
  t696 = extract<63:56>(v12616)
  t697 = extract<55:48>(v12616)
  t698 = extract<47:40>(v12616)
  t699 = extract<39:32>(v12616)
  t700 = extract<31:24>(v12616)
  t701 = extract<23:16>(v12616)
  t702 = extract<15:8>(v12616)
  t703 = extract<31:0>(v11799)
  t704 = (v12645 & 0x1fffff)
  t705 = extract<31:0>(v12686)
  t706 = -(v12669)
  t707 = extract<31:0>(v12754)
  t708 = (v12711 + extract<31:0>(v12737))
  t709 = extract<31:0>(v12737)
  t710 = (v12763 - v12714)
  t711 = (v12777 - extract<31:0>(v12754))
  t712 = (v12763 & 0x1fffff)
  t713 = (v12786 & 0x1fffff)
  t714 = extract<63:56>(v12867)
  t715 = extract<55:48>(v12867)
  t716 = extract<47:40>(v12867)
  t717 = extract<39:32>(v12867)
  t718 = extract<31:24>(v12867)
  t719 = extract<23:16>(v12867)
  t720 = extract<15:8>(v12867)
  t721 = extract<31:0>(v12867)
  t722 = -(v12811)
  t723 = (((~(v12731) & ~(v12735)) == 1) ? 0x1 : 0x0)
  t724 = (extract<31:0>(v12686) + v12772)
  t725 = (v12922 & 0x1fffff)
  t726 = extract<31:0>(v12945)
  t727 = (v12947 & v12772)
  t728 = (v12950 | extract<31:0>(v12911))
  t729 = (v12819 - v12811)
  t730 = (v12714 + v12983)
  t731 = -(v12986)
  t732 = (v12995 & 0x1fffff)
  t733 = extract<31:0>(v13018)
  t734 = (v13029 & v12983)
  t735 = (v13032 | extract<31:0>(v12981))
  t736 = (v12885 + v12958)
  t737 = (v13048 & 0x1fffff)
  t738 = (v13048 - v12888)
  t739 = (v13067 - v13040)
  t740 = (0x1fffff & v13076)
  t741 = extract<31:0>(v13116)
  t742 = -(v13059)
  t743 = (v12958 + extract<31:0>(v12867))
  t744 = (v13190 & 0x1fffff)
  t745 = (v13085 - v13059)
  t746 = extract<63:56>(v13265)
  t747 = extract<55:48>(v13265)
  t748 = extract<47:40>(v13265)
  t749 = extract<39:32>(v13265)
  t750 = extract<31:24>(v13265)
  t751 = extract<23:16>(v13265)
  t752 = extract<15:8>(v13265)
  t753 = (v13040 + v12888)
  t754 = -(v13294)
  t755 = (v13303 & 0x1fffff)
  t756 = (((((v13317 == 1) ? 0x1 : 0x0) & ((((~(v12975) & ~(v12979)) == 1) ? 0x1 : 0x0) | (((v13016 == 1) ? 0x1 : 0x0) & v12760))) | (((~(v13231) & ~(v13235)) == 1) ? 0x1 : 0x0)) ^ (((((v13204 == 1) ? 0x1 : 0x0) & ((((~(v12905) & ~(v12909)) == 1) ? 0x1 : 0x0) | (((v12943 == 1) ? 0x1 : 0x0) & v12919))) | (((~(v13149) & ~(v13153)) == 1) ? 0x1 : 0x0)) ^ (extract<7:0>(v13133) ^ extract<7:0>(v13116))))
  t757 = zext<?>(v13342)
  t758 = extract<63:56>(v13443)
  t759 = extract<55:48>(v13443)
  t760 = extract<47:40>(v13443)
  t761 = extract<39:32>(v13443)
  t762 = extract<31:24>(v13443)
  t763 = extract<23:16>(v13443)
  t764 = extract<15:8>(v13443)
  t765 = extract<63:56>(v14024)
  t766 = extract<55:48>(v14024)
  t767 = extract<47:40>(v14024)
  t768 = extract<39:32>(v14024)
  t769 = extract<31:24>(v14024)
  t770 = extract<23:16>(v14024)
  t771 = extract<15:8>(v14024)
  t772 = extract<63:56>(v14032)
  t773 = extract<55:48>(v14032)
  t774 = extract<47:40>(v14032)
  t775 = extract<39:32>(v14032)
  t776 = extract<31:24>(v14032)
  t777 = extract<23:16>(v14032)
  t778 = extract<15:8>(v14032)
  t779 = extract<63:56>(v14064)
  t780 = extract<55:48>(v14064)
  t781 = extract<47:40>(v14064)
  t782 = extract<39:32>(v14064)
  t783 = extract<31:24>(v14064)
  t784 = extract<23:16>(v14064)
  t785 = extract<15:8>(v14064)
  t786 = extract<63:56>(v14062)
  t787 = extract<55:48>(v14062)
  t788 = extract<47:40>(v14062)
  t789 = extract<39:32>(v14062)
  t790 = extract<31:24>(v14062)
  t791 = extract<23:16>(v14062)
  t792 = extract<15:8>(v14062)
  t793 = extract<7:0>(v14210)
  t794 = (0x2 * extract<7:0>(v14210))
  t795 = (0x3 * extract<7:0>(v14210))
  t796 = (0x4 * extract<7:0>(v14210))
  t797 = (0x5 * extract<7:0>(v14210))
  t798 = (0x6 * extract<7:0>(v14210))
  t799 = (0x7 * extract<7:0>(v14210))
  t800 = (0x8 * extract<7:0>(v14210))
  t801 = (0x9 * extract<7:0>(v14210))
  t802 = (0xa * extract<7:0>(v14210))
  t803 = (0xb * extract<7:0>(v14210))
  t804 = (0xc * extract<7:0>(v14210))
  t805 = (0xd * extract<7:0>(v14210))
  t806 = (0xe * extract<7:0>(v14210))
  t807 = (0xf * extract<7:0>(v14210))
  t808 = (0x10 * extract<7:0>(v14210))
  t809 = (0x11 * extract<7:0>(v14210))
  t810 = (0x12 * extract<7:0>(v14210))
  t811 = (0x13 * extract<7:0>(v14210))
  t812 = (0x14 * extract<7:0>(v14210))
  t813 = (0x15 * extract<7:0>(v14210))
  t814 = (0x16 * extract<7:0>(v14210))
  t815 = (0x17 * extract<7:0>(v14210))
  t816 = (0x18 * extract<7:0>(v14210))
  t817 = (0x19 * extract<7:0>(v14210))
  t818 = (0x1a * extract<7:0>(v14210))
  t819 = (0x1b * extract<7:0>(v14210))
  t820 = (0x1c * extract<7:0>(v14210))
  t821 = (0x1d * extract<7:0>(v14210))
  t822 = (0x1e * extract<7:0>(v14210))
  t823 = (0x1f * extract<7:0>(v14210))
  t824 = (0x20 * extract<7:0>(v14210))
  t825 = (0x21 * extract<7:0>(v14210))
  t826 = (0x22 * extract<7:0>(v14210))
  t827 = (0x23 * extract<7:0>(v14210))
  t828 = (0x24 * extract<7:0>(v14210))
  t829 = (0x25 * extract<7:0>(v14210))
  t830 = (0x26 * extract<7:0>(v14210))
  t831 = (0x27 * extract<7:0>(v14210))
  t832 = (0x28 * extract<7:0>(v14210))
  t833 = (0x29 * extract<7:0>(v14210))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x14038d0c9: pop rax
    rax = v2281;

    // 0x14038d18b: pop rbx
    rbx = v2056;

    // 0x14038d18c: pop rax
    rax = v2328;

    // 0x1427d8fcb: mov rax, qword ptr [r12]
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

    // 0x1410f8023: imul r8, rax
    r8 = v2888;

    // 0x1410f803a: mov rsi, rdi
    rsi = v2917;

    // 0x1410f804a: sub rcx, r8
    rcx = t3;

    // 0x1410f8054: add r10, r8
    r10 = t4;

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

    // 0x1410f8263: imul r10, rbx
    r10 = v3562;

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
    r10 = v3583;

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
    r10 = t5;

    // 0x1410f8331: imul r10, r9
    r10 = t6;

    // 0x1410f8335: mov rcx, r10
    rcx = v3828;

    // 0x1410f8338: shr rcx, 0x3c
    rcx = t7;

    // 0x1410f833c: mov r8, r10
    r8 = v3828;

    // 0x1410f833f: shr r8, 0x20
    r8 = t8;

    // 0x1410f8343: shr r8, cl
    r8 = t9;

    // 0x1410f8350: mov rbx, rax
    rbx = v3819;

    // 0x1410f8353: xor rbx, r11
    rbx = t10;

    // 0x1410f8356: imul rbx, r11
    rbx = t11;

    // 0x1410f835a: mov rcx, rbx
    rcx = v3868;

    // 0x1410f835d: shr rcx, 0x3c
    rcx = t12;

    // 0x1410f8361: mov r14, rbx
    r14 = v3868;

    // 0x1410f8364: shr r14, 0x20
    r14 = t13;

    // 0x1410f8368: shr r14, cl
    r14 = t14;

    // 0x1410f836b: xor r8, r10
    r8 = t15;

    // 0x1410f836e: imul r8, r9
    r8 = t16;

    // 0x1410f8372: xor r14, rbx
    r14 = t17;

    // 0x1410f8375: imul r14, r11
    r14 = t18;

    // 0x1410f8379: xor r14, r8
    r14 = t19;

    // 0x1410f8386: xor r9, r14
    r9 = t20;

    // 0x1410f8393: mov r11, rax
    r11 = v3819;

    // 0x1410f8396: xor r11, r10
    r11 = t21;

    // 0x1410f8399: imul r11, r10
    r11 = t22;

    // 0x1410f839d: mov rcx, r11
    rcx = v3946;

    // 0x1410f83a0: shr rcx, 0x3c
    rcx = t23;

    // 0x1410f83a4: mov rbx, r11
    rbx = v3946;

    // 0x1410f83a7: shr rbx, 0x20
    rbx = t24;

    // 0x1410f83ab: shr rbx, cl
    rbx = t25;

    // 0x1410f83ae: xor rbx, r11
    rbx = t26;

    // 0x1410f83b1: imul rbx, r10
    rbx = t27;

    // 0x1410f83b5: xor rbx, r8
    rbx = t28;

    // 0x1410f83c2: xor rcx, rbx
    rcx = t29;

    // 0x1410f83e5: mov r14, r11
    r14 = v4034;

    // 0x1410f83e8: or rcx, r9
    rcx = t30;

    // 0x1410f83eb: sete bl
    rbx = t31;

    // 0x1410f83f8: mov r10, rax
    r10 = v3819;

    // 0x1410f83ff: xor r10, r9
    r10 = t32;

    // 0x1410f8402: imul r10, r9
    r10 = t33;

    // 0x1410f8406: mov rcx, r10
    rcx = v4071;

    // 0x1410f8409: shr rcx, 0x3c
    rcx = t34;

    // 0x1410f840d: mov r11, r10
    r11 = v4071;

    // 0x1410f8410: shr r11, 0x20
    r11 = t35;

    // 0x1410f8414: shr r11, cl
    r11 = t36;

    // 0x1410f8417: xor r11, r10
    r11 = t37;

    // 0x1410f841a: imul r11, r9
    r11 = t38;

    // 0x1410f8421: xor r11, r8
    r11 = t39;

    // 0x1410f8437: sete r12b
    r12 = t40;

    // 0x1410f8452: mov r10, rax
    r10 = v3819;

    // 0x1410f8455: xor r10, r9
    r10 = t41;

    // 0x1410f8458: imul r10, r9
    r10 = t42;

    // 0x1410f845c: mov rcx, r10
    rcx = v4170;

    // 0x1410f845f: shr rcx, 0x3c
    rcx = t43;

    // 0x1410f8463: mov r11, r10
    r11 = v4170;

    // 0x1410f8466: shr r11, 0x20
    r11 = t44;

    // 0x1410f846a: shr r11, cl
    r11 = t45;

    // 0x1410f846d: xor r11, r10
    r11 = t46;

    // 0x1410f8470: imul r11, r9
    r11 = t47;

    // 0x1410f8474: xor r11, r8
    r11 = t48;

    // 0x1410f8477: sub r11, r15
    r11 = t49;

    // 0x1410f847e: sub r11, r14
    r11 = v4217;

    // 0x1410f8481: mov rax, r14
    rax = v4038;

    // 0x1410f8492: add r14, r11
    r14 = t50;

    // 0x1410f84af: mov r9, rdx
    r9 = v2796;

    // 0x1410f84c2: mov rbx, qword ptr [rbp - 0x70]
    rbx = v2851;

    // 0x1410f84c6: imul r8, rbx
    r8 = v4297;

    // 0x1410f84e8: add r13, rcx
    r13 = v4345;

    // 0x1410f84f8: mov r10, qword ptr [rbp - 0x18]
    r10 = v2673;

    // 0x1410f84fc: mov rdi, qword ptr [r10 + 0xa8]
    rdi = v2315;

    // 0x1410f852a: mov r11, rsi
    r11 = v2919;

    // 0x1410f8538: add r8, rcx
    r8 = v4378;

    // 0x1410f8569: imul rsi, rbx
    rsi = v4492;

    // 0x1410f8580: mov r8, rsi
    r8 = v4504;

    // 0x1410f859c: add rdx, r15
    rdx = v3809;

    // 0x1410f85a3: mov rax, qword ptr [r10]
    rax = v2710;

    // 0x1410f85d7: sub rdx, rcx
    rdx = v4641;

    // 0x1410f85ea: add r8, rcx
    r8 = v4667;

    // 0x1410f85f1: add r8, rsi
    r8 = v4675;

    // 0x1410f862c: imul r10, rbx
    r10 = v4745;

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
    rdi = t51;

    // 0x1410f88ef: imul rdi, rdx
    rdi = t52;

    // 0x1410f88f3: mov rcx, rdi
    rcx = v5699;

    // 0x1410f88f6: shr rcx, 0x3c
    rcx = t53;

    // 0x1410f88fa: mov rsi, rdi
    rsi = v5699;

    // 0x1410f88fd: shr rsi, 0x20
    rsi = t54;

    // 0x1410f8901: shr rsi, cl
    rsi = t55;

    // 0x1410f8912: xor rsi, rdi
    rsi = t56;

    // 0x1410f8915: imul rsi, rdx
    rsi = t57;

    // 0x1410f8923: mov r8, r15
    r8 = v5688;

    // 0x1410f8926: xor r8, rdi
    r8 = t58;

    // 0x1410f8929: imul r8, rdi
    r8 = t59;

    // 0x1410f892d: mov rcx, r8
    rcx = v5760;

    // 0x1410f8930: shr rcx, 0x3c
    rcx = t60;

    // 0x1410f8934: mov rdx, r8
    rdx = v5760;

    // 0x1410f8937: shr rdx, 0x20
    rdx = t61;

    // 0x1410f893b: shr rdx, cl
    rdx = t62;

    // 0x1410f893e: xor rdx, r8
    rdx = t63;

    // 0x1410f8941: imul rdx, rdi
    rdx = t64;

    // 0x1410f8945: xor rsi, rdx
    rsi = t65;

    // 0x1410f8952: mov r8, r15
    r8 = v5688;

    // 0x1410f8955: xor r8, rdi
    r8 = t66;

    // 0x1410f8958: imul r8, rdi
    r8 = t67;

    // 0x1410f895c: mov rcx, r8
    rcx = v5818;

    // 0x1410f895f: shr rcx, 0x3c
    rcx = t68;

    // 0x1410f8963: mov r10, r8
    r10 = v5818;

    // 0x1410f8966: shr r10, 0x20
    r10 = t69;

    // 0x1410f896a: shr r10, cl
    r10 = t70;

    // 0x1410f8977: xor rcx, rsi
    rcx = t71;

    // 0x1410f897a: xor r10, r8
    r10 = t72;

    // 0x1410f897d: imul r10, rdi
    r10 = t73;

    // 0x1410f8981: xor r10, rdx
    r10 = t74;

    // 0x1410f898e: xor rsi, r10
    rsi = t75;

    // 0x1410f8991: mov r10, r11
    r10 = v5661;

    // 0x1410f8997: mov r11, qword ptr [rbp - 0x90]
    r11 = v4285;

    // 0x1410f89a8: mov r13, rdi
    r13 = v5896;

    // 0x1410f89af: or rsi, rcx
    rsi = t76;

    // 0x1410f89b2: sete bl
    rbx = t77;

    // 0x1410f89bf: mov rdi, r15
    rdi = v5688;

    // 0x1410f89c2: xor rdi, rsi
    rdi = t78;

    // 0x1410f89c5: imul rdi, rsi
    rdi = t79;

    // 0x1410f89c9: mov rcx, rdi
    rcx = v5935;

    // 0x1410f89cc: shr rcx, 0x3c
    rcx = t80;

    // 0x1410f89d0: mov r8, rdi
    r8 = v5935;

    // 0x1410f89d3: shr r8, 0x20
    r8 = t81;

    // 0x1410f89d7: shr r8, cl
    r8 = t82;

    // 0x1410f89dd: xor r8, rdi
    r8 = t83;

    // 0x1410f89e0: imul r8, rsi
    r8 = t84;

    // 0x1410f89e4: xor r8, rdx
    r8 = t85;

    // 0x1410f89f6: sete sil
    rsi = t86;

    // 0x1410f89fa: mov r10, rsi
    r10 = v6006;

    // 0x1410f8a07: mov rdi, r15
    rdi = v5688;

    // 0x1410f8a0a: xor rdi, rsi
    rdi = t87;

    // 0x1410f8a0d: imul rdi, rsi
    rdi = t88;

    // 0x1410f8a11: mov rcx, rdi
    rcx = v6021;

    // 0x1410f8a14: shr rcx, 0x3c
    rcx = t89;

    // 0x1410f8a18: mov r8, rdi
    r8 = v6021;

    // 0x1410f8a1b: shr r8, 0x20
    r8 = t90;

    // 0x1410f8a1f: shr r8, cl
    r8 = t91;

    // 0x1410f8a28: xor r8, rdi
    r8 = t92;

    // 0x1410f8a2b: imul r8, rsi
    r8 = t93;

    // 0x1410f8a2f: xor r8, rdx
    r8 = t94;

    // 0x1410f8a32: sub r8, qword ptr [rbp - 0x40]
    r8 = t95;

    // 0x1410f8a36: sub r8, qword ptr [rbp - 0x48]
    r8 = v6077;

    // 0x1410f8a3a: sub r8, qword ptr [rbp - 0x50]
    r8 = v6085;

    // 0x1410f8a3e: sub r8, r9
    r8 = v6093;

    // 0x1410f8a4b: add rcx, r8
    rcx = t96;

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

    // 0x1410f8abd: imul rdi, rsi
    rdi = v6233;

    // 0x1410f8ac1: mov r11, rsi
    r11 = v6243;

    // 0x1410f8ac8: sub rax, rdx
    rax = v5527;

    // 0x1410f8acb: add rdx, rdi
    rdx = v6250;

    // 0x1410f8ace: sub rax, rdi
    rax = t97;

    // 0x1410f8ad1: add rdi, rcx
    rdi = v6250;

    // 0x1410f8ad4: sub r12, rdi
    r12 = t98;

    // 0x1410f8ad7: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v4141;

    // 0x1410f8ade: or rcx, qword ptr [rbp - 0xb0]
    rcx = v4021;

    // 0x1410f8ae9: or rcx, r13
    rcx = v5902;

    // 0x1410f8af0: mov rbx, rcx
    rbx = v6327;

    // 0x1410f8af3: add rdx, rax
    rdx = v6275;

    // 0x1410f8af6: sub r12, rax
    r12 = v6299;

    // 0x1410f8b01: add r12, rdx
    r12 = v6340;

    // 0x1410f8b18: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4376;

    // 0x1410f8b1f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v5501;

    // 0x1410f8b23: sub rcx, rdi
    rcx = t99;

    // 0x1410f8b26: add rcx, rax
    rcx = t100;

    // 0x1410f8b29: mov rsi, qword ptr [rbp - 8]
    rsi = v5488;

    // 0x1410f8b2d: sub rsi, rdi
    rsi = t101;

    // 0x1410f8b30: mov rax, r8
    rax = v6196;

    // 0x1410f8b37: sub rcx, rax
    rcx = v6411;

    // 0x1410f8b44: add rdx, rcx
    rdx = t102;

    // 0x1410f8b47: lea rcx, [rax + rdi]
    rcx = v6401;

    // 0x1410f8b4b: sub rsi, rax
    rsi = v6421;

    // 0x1410f8b4e: imul rdx, r11
    rdx = v6445;

    // 0x1410f8b52: add rcx, rdx
    rcx = t103;

    // 0x1410f8b55: sub rsi, rdx
    rsi = t104;

    // 0x1410f8b58: or rbx, r10
    rbx = v6052;

    // 0x1410f8b63: add rsi, rcx
    rsi = v6467;

    // 0x1410f8b6d: or eax, r15d
    rax = t105;

    // 0x1410f8b70: lea esi, [r14 + r15]
    rsi = t106;

    // 0x1410f8b74: mov edi, esi
    rdi = t106;

    // 0x1410f8b84: and edi, r11d
    rdi = t107;

    // 0x1410f8b8a: mov rdx, r15
    rdx = v5688;

    // 0x1410f8b8d: shr rdx, 0x15
    rdx = t108;

    // 0x1410f8b91: mov rcx, r14
    rcx = v5546;

    // 0x1410f8b9e: lea r10d, [rcx + rdx]
    r10 = t109;

    // 0x1410f8ba2: or ecx, edx
    rcx = t110;

    // 0x1410f8ba8: seta bl
    rbx = t111;

    // 0x1410f8baf: seta al
    rax = t112;

    // 0x1410f8bb5: add r10d, ebx
    r10 = t113;

    // 0x1410f8bb8: mov r9d, ebx
    r9 = t114;

    // 0x1410f8bbb: mov ebx, r10d
    rbx = t113;

    // 0x1410f8bbe: sub r10d, ecx
    r10 = t115;

    // 0x1410f8bc1: sub r10d, eax
    r10 = t116;

    // 0x1410f8bc4: mov edi, r10d
    rdi = t116;

    // 0x1410f8bc7: shl r10, 0x15
    r10 = t117;

    // 0x1410f8bcb: or rsi, r10
    rsi = v6686;

    // 0x1410f8bce: and ebx, r11d
    rbx = t118;

    // 0x1410f8bd1: and edi, r11d
    rdi = t119;

    // 0x1410f8bd4: mov r13, r14
    r13 = v5546;

    // 0x1410f8bd7: mov r12, r14
    r12 = v5546;

    // 0x1410f8bf1: mov r10, r15
    r10 = v5688;

    // 0x1410f8bf4: shr r10, 0x2a
    r10 = t120;

    // 0x1410f8bfc: lea eax, [r10 + r13]
    rax = t121;

    // 0x1410f8c00: or r13d, r10d
    r13 = t122;

    // 0x1410f8c09: seta r10b
    r10 = t123;

    // 0x1410f8c0d: mov r14d, r9d
    r14 = t114;

    // 0x1410f8c17: add edx, r9d
    rdx = t124;

    // 0x1410f8c23: sete r9b
    r9 = t125;

    // 0x1410f8c27: mov r8d, r9d
    r8 = t126;

    // 0x1410f8c2a: and r8d, r14d
    r8 = t127;

    // 0x1410f8c2d: or r8d, r10d
    r8 = t128;

    // 0x1410f8c35: seta r14b
    r14 = t129;

    // 0x1410f8c39: mov edi, dword ptr [rbp - 0x10]
    rdi = t130;

    // 0x1410f8c3c: add ecx, edi
    rcx = t131;

    // 0x1410f8c3e: neg ecx
    rcx = t132;

    // 0x1410f8c48: sete bl
    rbx = t133;

    // 0x1410f8c55: and rdx, rsi
    rdx = t134;

    // 0x1410f8c58: mov esi, ebx
    rsi = t135;

    // 0x1410f8c5a: and esi, edi
    rsi = t136;

    // 0x1410f8c5c: or esi, r14d
    rsi = t137;

    // 0x1410f8c5f: add eax, r8d
    rax = t138;

    // 0x1410f8c62: mov edi, eax
    rdi = t138;

    // 0x1410f8c64: and edi, r11d
    rdi = t139;

    // 0x1410f8c67: sub eax, r13d
    rax = t140;

    // 0x1410f8c6a: sub eax, esi
    rax = t141;

    // 0x1410f8c6c: and r11d, eax
    r11 = t142;

    // 0x1410f8c6f: shl rax, 0x2a
    rax = t143;

    // 0x1410f8c73: or rdx, rax
    rdx = t144;

    // 0x1410f8c76: mov rax, r12
    rax = v6718;

    // 0x1410f8c7d: shr r15, 0x3f
    r15 = t145;

    // 0x1410f8c81: mov ecx, r15d
    rcx = t146;

    // 0x1410f8c84: xor cl, al
    rcx = t147;

    // 0x1410f8c86: or r15b, al
    r15 = v7005;

    // 0x1410f8c89: xor r15b, cl
    r15 = t148;

    // 0x1410f8ca0: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v4687;

    // 0x1410f8ca7: mov r12, qword ptr [rbp - 0xd8]
    r12 = v5667;

    // 0x1410f8cb2: and r9b, byte ptr [rbp - 0x84]
    r9 = t149;

    // 0x1410f8cb9: or r10b, r9b
    r10 = t150;

    // 0x1410f8cbc: add r8d, dword ptr [rbp - 0x20]
    r8 = t151;

    // 0x1410f8cc7: sete al
    rax = t152;

    // 0x1410f8cca: and al, r10b
    rax = t153;

    // 0x1410f8ccd: or al, byte ptr [rbp - 0x38]
    rax = t154;

    // 0x1410f8cd0: xor al, r15b
    rax = t155;

    // 0x1410f8cd6: mov r12, qword ptr [rbp - 0x18]
    r12 = v2673;

    // 0x1410f8cda: mov r15, qword ptr [rbp - 0x50]
    r15 = v6141;

    // 0x1410f8ce2: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v6371;

    // 0x1410f8cee: mov rcx, qword ptr [rbp - 8]
    rcx = v6505;

    // 0x1410f8cf7: seta cl
    rcx = t156;

    // 0x1410f8cfa: and bl, byte ptr [rbp - 0x10]
    rbx = t157;

    // 0x1410f8cfd: or r14b, bl
    r14 = t158;

    // 0x1410f8d00: add esi, r13d
    rsi = t159;

    // 0x1410f8d03: neg esi
    rsi = t160;

    // 0x1410f8d0b: sete bl
    rbx = t161;

    // 0x1410f8d0e: and bl, r14b
    rbx = t162;

    // 0x1410f8d11: or bl, cl
    rbx = t163;

    // 0x1410f8d13: xor bl, al
    rbx = t164;

    // 0x1410f8d15: movzx eax, bl
    rax = t165;

    // 0x1410f8d18: shl rax, 0x3f
    rax = t166;

    // 0x1410f8d1c: btr rdx, 0x3f
    rdx = t167;

    // 0x1410f8d21: or rdx, rax
    rdx = t168;

    // 0x1410f8d24: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v5514;

    // 0x1410f8d2b: sub rdi, rdx
    rdi = t169;

    // 0x1410f8d2e: mov rax, rdi
    rax = v7254;

    // 0x1410f8d31: mov r8, qword ptr [rbp - 0x98]
    r8 = v3331;

    // 0x1410f8d3c: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v5550;

    // 0x1410f8d43: mov rcx, rsi
    rcx = v7270;

    // 0x1410f8d46: sub rcx, rdx
    rcx = t170;

    // 0x1410f8d49: add rdx, rax
    rdx = v7245;

    // 0x1410f8d4c: sub rcx, rax
    rcx = v7274;

    // 0x1410f8d4f: sub rdi, rax
    rdi = v7254;

    // 0x1410f8d52: mov rbx, qword ptr [rbp - 0x48]
    rbx = v6243;

    // 0x1410f8d56: imul rcx, rbx
    rcx = v7290;

    // 0x1410f8d5a: add rdx, rcx
    rdx = t171;

    // 0x1410f8d5d: sub rdi, rcx
    rdi = t172;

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

    // 0x1410f8e1f: imul rdi, rbx
    rdi = v7541;

    // 0x1410f8e23: add rdx, rdi
    rdx = v7549;

    // 0x1410f8e26: sub r9, rdx
    r9 = t173;

    // 0x1410f8e36: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v4376;

    // 0x1410f8e3d: sub rsi, r10
    rsi = v7578;

    // 0x1410f8e43: lea rdx, [r10 + rdi]
    rdx = v7549;

    // 0x1410f8e4a: mov r8, r13
    r8 = v7387;

    // 0x1410f8e51: sub rsi, r8
    rsi = v7598;

    // 0x1410f8e54: mov rdi, rsi
    rdi = v7612;

    // 0x1410f8e64: add rdx, r8
    rdx = v7596;

    // 0x1410f8e67: sub r9, r8
    r9 = v7561;

    // 0x1410f8e6e: add rdx, rsi
    rdx = v7632;

    // 0x1410f8e71: sub r9, rsi
    r9 = v7640;

    // 0x1410f8e74: mov rsi, r9
    rsi = v7660;

    // 0x1410f8e7b: add rsi, rdx
    rsi = v7652;

    // 0x1410f8e90: add rdx, rcx
    rdx = v7693;

    // 0x1410f8e93: imul rdx, qword ptr [rbp - 0xc0]
    rdx = v7695;

    // 0x1410f8eb4: sub rcx, rsi
    rcx = v7707;

    // 0x1410f8ecc: sub rcx, rdi
    rcx = v7723;

    // 0x1410f8edb: sub rcx, r9
    rcx = v7745;

    // 0x1410f8eef: sub rcx, r10
    rcx = v7759;

    // 0x1410f8ef9: add rax, qword ptr [rbp - 0x80]
    rax = v2792;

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

    // 0x1403d6045: mov rsp, r12
    rsp = v7126;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v7141;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v7154;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v2054;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v2058;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v7332;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v7463;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v2053;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v2055;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v2057;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v2403;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v2059;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v7674;

    // 0x14023c7c0: mov rdi, rdx
    rdi = v7957;

    // 0x14023c7cf: mov r13, rdx
    r13 = v7957;

    // 0x14023c7d6: mov rdx, r13
    rdx = v8091;

    // 0x14023c7dd: mov rcx, r13
    rcx = v8091;

    // 0x14023cb0e: pop rbx
    rbx = v7951;

    // 0x14023cb0f: pop rbp
    rbp = v7943;

    // 0x14023cb10: pop rdi
    rdi = v7953;

    // 0x14023cb11: pop rsi
    rsi = v7921;

    // 0x14023cb12: pop r12
    r12 = v7911;

    // 0x14023cb14: pop r13
    r13 = v7935;

    // 0x14023cb16: pop r14
    r14 = v7913;

    // 0x14023cb18: pop r15
    r15 = v7937;

    // 0x14038d0ae: pop rax
    rax = v8135;

    // 0x14038d0c9: pop rax
    rax = v8392;

    // 0x14038d18b: pop rbx
    rbx = v8145;

    // 0x14038d18c: pop rax
    rax = v8439;

    // 0x14171f631: mov rax, qword ptr [r12]
    rax = v8788;

    // 0x1410f7fa8: mov rbp, rsp
    rbp = v8881;

    // 0x1410f7fb2: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v8501;

    // 0x1410f7fba: mov r14, qword ptr [r12 + 0xf0]
    r14 = v8517;

    // 0x1410f7fc2: mov rdx, qword ptr [r12 + 0x198]
    rdx = v8842;

    // 0x1410f7fdb: mov r8, rax
    r8 = v8922;

    // 0x1410f800b: mov r10, r8
    r10 = v8929;

    // 0x1410f8011: mov r8, qword ptr [r12 + 0x50]
    r8 = v8163;

    // 0x1410f8016: add r8, rcx
    r8 = t174;

    // 0x1410f8019: mov r9, rsi
    r9 = v8903;

    // 0x1410f8020: sub r8, rsi
    r8 = t175;

    // 0x1410f803a: mov rsi, rdi
    rsi = v9028;

    // 0x1410f804a: sub rcx, r8
    rcx = v9042;

    // 0x1410f8054: add r10, r8
    r10 = v9062;

    // 0x1410f8057: add r10, rcx
    r10 = v9070;

    // 0x1410f8068: mov r9, r14
    r9 = v8905;

    // 0x1410f806b: xor r9, r8
    r9 = v9097;

    // 0x1410f8072: mov rcx, r9
    rcx = v9108;

    // 0x1410f8079: mov r10, r9
    r10 = v9108;

    // 0x1410f8090: mov rbx, r14
    rbx = v8905;

    // 0x1410f8093: xor rbx, r11
    rbx = v9144;

    // 0x1410f809a: mov rcx, rbx
    rcx = v9155;

    // 0x1410f80a1: mov r9, rbx
    r9 = v9155;

    // 0x1410f80c3: mov rbx, r14
    rbx = v8905;

    // 0x1410f80c6: mov r15, r14
    r15 = v8905;

    // 0x1410f80c9: xor rbx, r11
    rbx = v9206;

    // 0x1410f80d0: mov rcx, rbx
    rcx = v9219;

    // 0x1410f80d7: mov r14, rbx
    r14 = v9219;

    // 0x1410f810f: mov rbx, r15
    rbx = v9210;

    // 0x1410f8112: xor rbx, r11
    rbx = v9285;

    // 0x1410f8119: mov rcx, rbx
    rcx = v9296;

    // 0x1410f8120: mov r14, rbx
    r14 = v9296;

    // 0x1410f8153: mov r11, r15
    r11 = v9210;

    // 0x1410f8156: mov r12, r15
    r12 = v9210;

    // 0x1410f8159: xor r11, r10
    r11 = v9368;

    // 0x1410f8160: mov rcx, r11
    rcx = v9381;

    // 0x1410f8167: mov r14, r11
    r14 = v9381;

    // 0x1410f8192: mov r15, rcx
    r15 = v9442;

    // 0x1410f81a6: mov r9, r12
    r9 = v9372;

    // 0x1410f81a9: xor r9, r11
    r9 = v9462;

    // 0x1410f81b0: mov rcx, r9
    rcx = v9473;

    // 0x1410f81b7: mov r10, r9
    r10 = v9473;

    // 0x1410f81ce: mov r14, r12
    r14 = v9372;

    // 0x1410f81d1: xor r14, rbx
    r14 = v9509;

    // 0x1410f81d8: mov rcx, r14
    rcx = v9520;

    // 0x1410f81df: mov r9, r14
    r9 = v9520;

    // 0x1410f8201: mov rbx, r12
    rbx = v9372;

    // 0x1410f8204: xor rbx, r11
    rbx = v9571;

    // 0x1410f820b: mov rcx, rbx
    rcx = v9582;

    // 0x1410f8212: mov r14, rbx
    r14 = v9582;

    // 0x1410f8256: sub r10, r8
    r10 = v9671;

    // 0x1410f8278: mov r14, r12
    r14 = v9372;

    // 0x1410f827f: xor r14, rbx
    r14 = v9707;

    // 0x1410f8286: mov rcx, r14
    rcx = v9729;

    // 0x1410f828d: mov r15, r14
    r15 = v9729;

    // 0x1410f82b6: mov r13, rbx
    r13 = v9800;

    // 0x1410f82c3: mov r14, r12
    r14 = v9372;

    // 0x1410f82c6: xor r14, rbx
    r14 = v9804;

    // 0x1410f82cd: mov rcx, r14
    rcx = v9815;

    // 0x1410f82d4: mov r15, r14
    r15 = v9815;

    // 0x1410f82f6: add r10, r8
    r10 = v9647;

    // 0x1410f82f9: sub r15, r10
    r15 = v9875;

    // 0x1410f830d: add rcx, r10
    rcx = v9882;

    // 0x1410f8310: mov r15, rcx
    r15 = v9912;

    // 0x1410f8313: mov rax, qword ptr [rbp - 0x18]
    rax = v8784;

    // 0x1410f8317: mov rcx, qword ptr [rax + 0x158]
    rcx = v8151;

    // 0x1410f8328: mov r10, rcx
    r10 = v9924;

    // 0x1410f832b: mov rax, rcx
    rax = v9924;

    // 0x1410f832e: xor r10, r9
    r10 = t176;

    // 0x1410f8331: imul r10, r9
    r10 = t177;

    // 0x1410f8335: mov rcx, r10
    rcx = v9939;

    // 0x1410f8338: shr rcx, 0x3c
    rcx = t178;

    // 0x1410f833c: mov r8, r10
    r8 = v9939;

    // 0x1410f833f: shr r8, 0x20
    r8 = t179;

    // 0x1410f8343: shr r8, cl
    r8 = t180;

    // 0x1410f8350: mov rbx, rax
    rbx = v9930;

    // 0x1410f8353: xor rbx, r11
    rbx = t181;

    // 0x1410f8356: imul rbx, r11
    rbx = t182;

    // 0x1410f835a: mov rcx, rbx
    rcx = v9979;

    // 0x1410f835d: shr rcx, 0x3c
    rcx = t183;

    // 0x1410f8361: mov r14, rbx
    r14 = v9979;

    // 0x1410f8364: shr r14, 0x20
    r14 = t184;

    // 0x1410f8368: shr r14, cl
    r14 = t185;

    // 0x1410f836b: xor r8, r10
    r8 = t186;

    // 0x1410f836e: imul r8, r9
    r8 = t187;

    // 0x1410f8372: xor r14, rbx
    r14 = t188;

    // 0x1410f8375: imul r14, r11
    r14 = t189;

    // 0x1410f8379: xor r14, r8
    r14 = t190;

    // 0x1410f8386: xor r9, r14
    r9 = t191;

    // 0x1410f8393: mov r11, rax
    r11 = v9930;

    // 0x1410f8396: xor r11, r10
    r11 = t192;

    // 0x1410f8399: imul r11, r10
    r11 = t193;

    // 0x1410f839d: mov rcx, r11
    rcx = v10057;

    // 0x1410f83a0: shr rcx, 0x3c
    rcx = t194;

    // 0x1410f83a4: mov rbx, r11
    rbx = v10057;

    // 0x1410f83a7: shr rbx, 0x20
    rbx = t195;

    // 0x1410f83ab: shr rbx, cl
    rbx = t196;

    // 0x1410f83ae: xor rbx, r11
    rbx = t197;

    // 0x1410f83b1: imul rbx, r10
    rbx = t198;

    // 0x1410f83b5: xor rbx, r8
    rbx = t199;

    // 0x1410f83c2: xor rcx, rbx
    rcx = t200;

    // 0x1410f83d3: sub r11, r15
    r11 = v10122;

    // 0x1410f83e5: mov r14, r11
    r14 = v10145;

    // 0x1410f83e8: or rcx, r9
    rcx = t201;

    // 0x1410f83eb: sete bl
    rbx = t202;

    // 0x1410f83f8: mov r10, rax
    r10 = v9930;

    // 0x1410f83ff: xor r10, r9
    r10 = t203;

    // 0x1410f8402: imul r10, r9
    r10 = t204;

    // 0x1410f8406: mov rcx, r10
    rcx = v10182;

    // 0x1410f8409: shr rcx, 0x3c
    rcx = t205;

    // 0x1410f840d: mov r11, r10
    r11 = v10182;

    // 0x1410f8410: shr r11, 0x20
    r11 = t206;

    // 0x1410f8414: shr r11, cl
    r11 = t207;

    // 0x1410f8417: xor r11, r10
    r11 = t208;

    // 0x1410f841a: imul r11, r9
    r11 = t209;

    // 0x1410f8421: xor r11, r8
    r11 = t210;

    // 0x1410f8437: sete r12b
    r12 = t211;

    // 0x1410f8452: mov r10, rax
    r10 = v9930;

    // 0x1410f8455: xor r10, r9
    r10 = t212;

    // 0x1410f8458: imul r10, r9
    r10 = t213;

    // 0x1410f845c: mov rcx, r10
    rcx = v10281;

    // 0x1410f845f: shr rcx, 0x3c
    rcx = t214;

    // 0x1410f8463: mov r11, r10
    r11 = v10281;

    // 0x1410f8466: shr r11, 0x20
    r11 = t215;

    // 0x1410f846a: shr r11, cl
    r11 = t216;

    // 0x1410f846d: xor r11, r10
    r11 = t217;

    // 0x1410f8470: imul r11, r9
    r11 = t218;

    // 0x1410f8474: xor r11, r8
    r11 = t219;

    // 0x1410f8477: sub r11, r15
    r11 = v10321;

    // 0x1410f847e: sub r11, r14
    r11 = v10328;

    // 0x1410f8481: mov rax, r14
    rax = v10149;

    // 0x1410f8492: add r14, r11
    r14 = t220;

    // 0x1410f84af: mov r9, rdx
    r9 = v8907;

    // 0x1410f84c2: mov rbx, qword ptr [rbp - 0x70]
    rbx = v8962;

    // 0x1410f84cd: sub rdi, r8
    rdi = v10422;

    // 0x1410f84e1: add r13, r8
    r13 = v10448;

    // 0x1410f84e8: add r13, rcx
    r13 = v10456;

    // 0x1410f84f8: mov r10, qword ptr [rbp - 0x18]
    r10 = v8784;

    // 0x1410f84fc: mov rdi, qword ptr [r10 + 0xa8]
    rdi = v8426;

    // 0x1410f852a: mov r11, rsi
    r11 = v9030;

    // 0x1410f8534: imul r8, rdx
    r8 = v10520;

    // 0x1410f856d: add rsi, rcx
    rsi = v10577;

    // 0x1410f8580: mov r8, rsi
    r8 = v10615;

    // 0x1410f859c: add rdx, r15
    rdx = v9920;

    // 0x1410f85a3: mov rax, qword ptr [r10]
    rax = v8821;

    // 0x1410f85a6: add rax, rdx
    rax = v10688;

    // 0x1410f85d7: sub rdx, rcx
    rdx = v10752;

    // 0x1410f85ea: add r8, rcx
    r8 = v10778;

    // 0x1410f85f1: add r8, rsi
    r8 = v10786;

    // 0x1410f863a: mov rdi, qword ptr [rbp - 0x78]
    rdi = v9372;

    // 0x1410f864f: mov rax, rdi
    rax = v10879;

    // 0x1410f8655: mov r14, rax
    r14 = v10890;

    // 0x1410f8658: mov rcx, rdx
    rcx = v10891;

    // 0x1410f866c: mov rax, rsi
    rax = v10872;

    // 0x1410f8672: mov r8, rax
    r8 = v10912;

    // 0x1410f8675: mov r9, rdx
    r9 = v10913;

    // 0x1410f867a: add r8, r14
    r8 = v10895;

    // 0x1410f86a7: mov rdx, r8
    rdx = v10929;

    // 0x1410f86ae: mov rsi, r8
    rsi = v10929;

    // 0x1410f86ef: mov rax, r8
    rax = v10929;

    // 0x1410f8762: mov rdi, rdx
    rdi = v11328;

    // 0x1410f876d: add r11, r10
    r11 = v11348;

    // 0x1410f877d: mov r9, qword ptr [rbp - 0x78]
    r9 = v9372;

    // 0x1410f8781: mov rsi, r9
    rsi = v11374;

    // 0x1410f8792: mov rax, rsi
    rax = v11378;

    // 0x1410f8798: mov r8, rax
    r8 = v11389;

    // 0x1410f87b5: mov rdx, r9
    rdx = v11374;

    // 0x1410f87d1: add rax, r8
    rax = v11394;

    // 0x1410f87e9: lea rsi, [rax + r8]
    rsi = v11496;

    // 0x1410f87ed: mov r9, rsi
    r9 = v11498;

    // 0x1410f87f0: sub rsi, r10
    rsi = v11498;

    // 0x1410f87f6: mov r10, rax
    r10 = v11463;

    // 0x1410f8826: mov r8, qword ptr [rbp - 0x18]
    r8 = v8784;

    // 0x1410f882a: mov r12, qword ptr [r8 + 8]
    r12 = v8106;

    // 0x1410f882e: mov rax, qword ptr [r8 + 0x30]
    rax = v7907;

    // 0x1410f8836: mov rax, qword ptr [r8 + 0x88]
    rax = v8154;

    // 0x1410f8841: mov rax, qword ptr [r8 + 0xe8]
    rax = v7931;

    // 0x1410f884f: mov rax, qword ptr [r8 + 0x150]
    rax = v8514;

    // 0x1410f8856: mov r9, qword ptr [r8 + 0x170]
    r9 = v8113;

    // 0x1410f886b: mov r9, qword ptr [rbp - 0x10]
    r9 = v9078;

    // 0x1410f8896: mov r9, qword ptr [rbp - 0x60]
    r9 = v10556;

    // 0x1410f88b6: sub rcx, rdi
    rcx = v11738;

    // 0x1410f88b9: add rdi, r11
    rdi = v11356;

    // 0x1410f88c9: mov r11, qword ptr [rbp - 0x28]
    r11 = v10730;

    // 0x1410f88d1: add rdx, rcx
    rdx = v11764;

    // 0x1410f88e5: mov r15, qword ptr [rbp - 0x38]
    r15 = v9930;

    // 0x1410f88e9: mov rdi, r15
    rdi = v11799;

    // 0x1410f88ec: xor rdi, rdx
    rdi = t221;

    // 0x1410f88ef: imul rdi, rdx
    rdi = t222;

    // 0x1410f88f3: mov rcx, rdi
    rcx = v11810;

    // 0x1410f88f6: shr rcx, 0x3c
    rcx = t223;

    // 0x1410f88fa: mov rsi, rdi
    rsi = v11810;

    // 0x1410f88fd: shr rsi, 0x20
    rsi = t224;

    // 0x1410f8901: shr rsi, cl
    rsi = t225;

    // 0x1410f890e: sub r9, qword ptr [rbp - 0x30]
    r9 = v11839;

    // 0x1410f8912: xor rsi, rdi
    rsi = t226;

    // 0x1410f8915: imul rsi, rdx
    rsi = t227;

    // 0x1410f8923: mov r8, r15
    r8 = v11799;

    // 0x1410f8926: xor r8, rdi
    r8 = t228;

    // 0x1410f8929: imul r8, rdi
    r8 = t229;

    // 0x1410f892d: mov rcx, r8
    rcx = v11871;

    // 0x1410f8930: shr rcx, 0x3c
    rcx = t230;

    // 0x1410f8934: mov rdx, r8
    rdx = v11871;

    // 0x1410f8937: shr rdx, 0x20
    rdx = t231;

    // 0x1410f893b: shr rdx, cl
    rdx = t232;

    // 0x1410f893e: xor rdx, r8
    rdx = t233;

    // 0x1410f8941: imul rdx, rdi
    rdx = t234;

    // 0x1410f8945: xor rsi, rdx
    rsi = t235;

    // 0x1410f8952: mov r8, r15
    r8 = v11799;

    // 0x1410f8955: xor r8, rdi
    r8 = t236;

    // 0x1410f8958: imul r8, rdi
    r8 = t237;

    // 0x1410f895c: mov rcx, r8
    rcx = v11929;

    // 0x1410f895f: shr rcx, 0x3c
    rcx = t238;

    // 0x1410f8963: mov r10, r8
    r10 = v11929;

    // 0x1410f8966: shr r10, 0x20
    r10 = t239;

    // 0x1410f896a: shr r10, cl
    r10 = t240;

    // 0x1410f8977: xor rcx, rsi
    rcx = t241;

    // 0x1410f897a: xor r10, r8
    r10 = t242;

    // 0x1410f897d: imul r10, rdi
    r10 = t243;

    // 0x1410f8981: xor r10, rdx
    r10 = t244;

    // 0x1410f898e: xor rsi, r10
    rsi = t245;

    // 0x1410f8991: mov r10, r11
    r10 = v11772;

    // 0x1410f8997: mov r11, qword ptr [rbp - 0x90]
    r11 = v10396;

    // 0x1410f89a8: mov r13, rdi
    r13 = v12007;

    // 0x1410f89af: or rsi, rcx
    rsi = t246;

    // 0x1410f89b2: sete bl
    rbx = t247;

    // 0x1410f89bf: mov rdi, r15
    rdi = v11799;

    // 0x1410f89c2: xor rdi, rsi
    rdi = t248;

    // 0x1410f89c5: imul rdi, rsi
    rdi = t249;

    // 0x1410f89c9: mov rcx, rdi
    rcx = v12046;

    // 0x1410f89cc: shr rcx, 0x3c
    rcx = t250;

    // 0x1410f89d0: mov r8, rdi
    r8 = v12046;

    // 0x1410f89d3: shr r8, 0x20
    r8 = t251;

    // 0x1410f89d7: shr r8, cl
    r8 = t252;

    // 0x1410f89dd: xor r8, rdi
    r8 = t253;

    // 0x1410f89e0: imul r8, rsi
    r8 = t254;

    // 0x1410f89e4: xor r8, rdx
    r8 = t255;

    // 0x1410f89f6: sete sil
    rsi = t256;

    // 0x1410f89fa: mov r10, rsi
    r10 = v12117;

    // 0x1410f8a07: mov rdi, r15
    rdi = v11799;

    // 0x1410f8a0a: xor rdi, rsi
    rdi = t257;

    // 0x1410f8a0d: imul rdi, rsi
    rdi = t258;

    // 0x1410f8a11: mov rcx, rdi
    rcx = v12132;

    // 0x1410f8a14: shr rcx, 0x3c
    rcx = t259;

    // 0x1410f8a18: mov r8, rdi
    r8 = v12132;

    // 0x1410f8a1b: shr r8, 0x20
    r8 = t260;

    // 0x1410f8a1f: shr r8, cl
    r8 = t261;

    // 0x1410f8a28: xor r8, rdi
    r8 = t262;

    // 0x1410f8a2b: imul r8, rsi
    r8 = t263;

    // 0x1410f8a2f: xor r8, rdx
    r8 = t264;

    // 0x1410f8a32: sub r8, qword ptr [rbp - 0x40]
    r8 = v12181;

    // 0x1410f8a36: sub r8, qword ptr [rbp - 0x48]
    r8 = v12188;

    // 0x1410f8a3a: sub r8, qword ptr [rbp - 0x50]
    r8 = v12196;

    // 0x1410f8a3e: sub r8, r9
    r8 = v12204;

    // 0x1410f8a4b: add rcx, r8
    rcx = t265;

    // 0x1410f8a4e: add r9, qword ptr [rbp - 0x58]
    r9 = v10690;

    // 0x1410f8a63: add rdx, rcx
    rdx = v12240;

    // 0x1410f8a6a: mov rdi, r11
    rdi = v11998;

    // 0x1410f8a75: mov rdx, r14
    rdx = v11657;

    // 0x1410f8a7b: sub r12, rdx
    r12 = v11597;

    // 0x1410f8a7e: mov r8, qword ptr [rbp - 0x98]
    r8 = v9442;

    // 0x1410f8a85: mov rcx, r8
    rcx = v12307;

    // 0x1410f8a8c: add rdx, rcx
    rdx = v12311;

    // 0x1410f8a9c: mov r9, r11
    r9 = v11998;

    // 0x1410f8a9f: sub rsi, rdx
    rsi = v12325;

    // 0x1410f8aaf: mov rsi, qword ptr [rbp - 0xb8]
    rsi = v9846;

    // 0x1410f8ab6: or rsi, qword ptr [rbp - 0xc0]
    rsi = v9681;

    // 0x1410f8ac1: mov r11, rsi
    r11 = v12354;

    // 0x1410f8ac8: sub rax, rdx
    rax = v11638;

    // 0x1410f8acb: add rdx, rdi
    rdx = v12361;

    // 0x1410f8ace: sub rax, rdi
    rax = v12378;

    // 0x1410f8ad1: add rdi, rcx
    rdi = v12311;

    // 0x1410f8ad4: sub r12, rdi
    r12 = v12299;

    // 0x1410f8ad7: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v10252;

    // 0x1410f8ade: or rcx, qword ptr [rbp - 0xb0]
    rcx = v10132;

    // 0x1410f8ae9: or rcx, r13
    rcx = v12013;

    // 0x1410f8af0: mov rbx, rcx
    rbx = v12438;

    // 0x1410f8af3: add rdx, rax
    rdx = v12445;

    // 0x1410f8af6: sub r12, rax
    r12 = v12410;

    // 0x1410f8b01: add r12, rdx
    r12 = v12451;

    // 0x1410f8b18: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v10487;

    // 0x1410f8b1f: mov rdi, qword ptr [rbp - 0x20]
    rdi = v11612;

    // 0x1410f8b23: sub rcx, rdi
    rcx = t266;

    // 0x1410f8b26: add rcx, rax
    rcx = t267;

    // 0x1410f8b29: mov rsi, qword ptr [rbp - 8]
    rsi = v11599;

    // 0x1410f8b2d: sub rsi, rdi
    rsi = t268;

    // 0x1410f8b30: mov rax, r8
    rax = v12307;

    // 0x1410f8b37: sub rcx, rax
    rcx = v12522;

    // 0x1410f8b44: add rdx, rcx
    rdx = t269;

    // 0x1410f8b47: lea rcx, [rax + rdi]
    rcx = v12512;

    // 0x1410f8b4b: sub rsi, rax
    rsi = v12532;

    // 0x1410f8b52: add rcx, rdx
    rcx = v12564;

    // 0x1410f8b55: sub rsi, rdx
    rsi = v12566;

    // 0x1410f8b58: or rbx, r10
    rbx = v12163;

    // 0x1410f8b63: add rsi, rcx
    rsi = v12578;

    // 0x1410f8b6d: or eax, r15d
    rax = t270;

    // 0x1410f8b70: lea esi, [r14 + r15]
    rsi = t271;

    // 0x1410f8b74: mov edi, esi
    rdi = t271;

    // 0x1410f8b84: and edi, r11d
    rdi = t272;

    // 0x1410f8b8a: mov rdx, r15
    rdx = v11799;

    // 0x1410f8b8d: shr rdx, 0x15
    rdx = t273;

    // 0x1410f8b91: mov rcx, r14
    rcx = v11657;

    // 0x1410f8b9e: lea r10d, [rcx + rdx]
    r10 = t274;

    // 0x1410f8ba2: or ecx, edx
    rcx = t275;

    // 0x1410f8ba8: seta bl
    rbx = t276;

    // 0x1410f8baf: seta al
    rax = t277;

    // 0x1410f8bb5: add r10d, ebx
    r10 = t278;

    // 0x1410f8bb8: mov r9d, ebx
    r9 = t279;

    // 0x1410f8bbb: mov ebx, r10d
    rbx = t278;

    // 0x1410f8bbe: sub r10d, ecx
    r10 = t280;

    // 0x1410f8bc1: sub r10d, eax
    r10 = t281;

    // 0x1410f8bc4: mov edi, r10d
    rdi = t281;

    // 0x1410f8bc7: shl r10, 0x15
    r10 = t282;

    // 0x1410f8bcb: or rsi, r10
    rsi = v12797;

    // 0x1410f8bce: and ebx, r11d
    rbx = t283;

    // 0x1410f8bd1: and edi, r11d
    rdi = t284;

    // 0x1410f8bd4: mov r13, r14
    r13 = v11657;

    // 0x1410f8bd7: mov r12, r14
    r12 = v11657;

    // 0x1410f8bf1: mov r10, r15
    r10 = v11799;

    // 0x1410f8bf4: shr r10, 0x2a
    r10 = t285;

    // 0x1410f8bfc: lea eax, [r10 + r13]
    rax = t286;

    // 0x1410f8c00: or r13d, r10d
    r13 = t287;

    // 0x1410f8c09: seta r10b
    r10 = t288;

    // 0x1410f8c0d: mov r14d, r9d
    r14 = t279;

    // 0x1410f8c17: add edx, r9d
    rdx = t289;

    // 0x1410f8c23: sete r9b
    r9 = t290;

    // 0x1410f8c27: mov r8d, r9d
    r8 = t291;

    // 0x1410f8c2a: and r8d, r14d
    r8 = t292;

    // 0x1410f8c2d: or r8d, r10d
    r8 = t293;

    // 0x1410f8c35: seta r14b
    r14 = t294;

    // 0x1410f8c39: mov edi, dword ptr [rbp - 0x10]
    rdi = t295;

    // 0x1410f8c3c: add ecx, edi
    rcx = t296;

    // 0x1410f8c3e: neg ecx
    rcx = t297;

    // 0x1410f8c48: sete bl
    rbx = t298;

    // 0x1410f8c55: and rdx, rsi
    rdx = t299;

    // 0x1410f8c58: mov esi, ebx
    rsi = t300;

    // 0x1410f8c5a: and esi, edi
    rsi = t301;

    // 0x1410f8c5c: or esi, r14d
    rsi = t302;

    // 0x1410f8c5f: add eax, r8d
    rax = t303;

    // 0x1410f8c62: mov edi, eax
    rdi = t303;

    // 0x1410f8c64: and edi, r11d
    rdi = t304;

    // 0x1410f8c67: sub eax, r13d
    rax = t305;

    // 0x1410f8c6a: sub eax, esi
    rax = t306;

    // 0x1410f8c6c: and r11d, eax
    r11 = t307;

    // 0x1410f8c6f: shl rax, 0x2a
    rax = t308;

    // 0x1410f8c73: or rdx, rax
    rdx = t309;

    // 0x1410f8c76: mov rax, r12
    rax = v12829;

    // 0x1410f8c7d: shr r15, 0x3f
    r15 = t310;

    // 0x1410f8c81: mov ecx, r15d
    rcx = t311;

    // 0x1410f8c84: xor cl, al
    rcx = t312;

    // 0x1410f8c86: or r15b, al
    r15 = v13116;

    // 0x1410f8c89: xor r15b, cl
    r15 = t313;

    // 0x1410f8ca0: mov rcx, qword ptr [rbp - 0xf0]
    rcx = v10798;

    // 0x1410f8ca7: mov r12, qword ptr [rbp - 0xd8]
    r12 = v11778;

    // 0x1410f8cb2: and r9b, byte ptr [rbp - 0x84]
    r9 = t314;

    // 0x1410f8cb9: or r10b, r9b
    r10 = t315;

    // 0x1410f8cbc: add r8d, dword ptr [rbp - 0x20]
    r8 = t316;

    // 0x1410f8cc7: sete al
    rax = t317;

    // 0x1410f8cca: and al, r10b
    rax = t318;

    // 0x1410f8ccd: or al, byte ptr [rbp - 0x38]
    rax = t319;

    // 0x1410f8cd0: xor al, r15b
    rax = t320;

    // 0x1410f8cd6: mov r12, qword ptr [rbp - 0x18]
    r12 = v8784;

    // 0x1410f8cda: mov r15, qword ptr [rbp - 0x50]
    r15 = v12252;

    // 0x1410f8ce2: mov rcx, qword ptr [rbp - 0xd0]
    rcx = v12482;

    // 0x1410f8cee: mov rcx, qword ptr [rbp - 8]
    rcx = v12616;

    // 0x1410f8cf7: seta cl
    rcx = t321;

    // 0x1410f8cfa: and bl, byte ptr [rbp - 0x10]
    rbx = t322;

    // 0x1410f8cfd: or r14b, bl
    r14 = t323;

    // 0x1410f8d00: add esi, r13d
    rsi = t324;

    // 0x1410f8d03: neg esi
    rsi = t325;

    // 0x1410f8d0b: sete bl
    rbx = t326;

    // 0x1410f8d0e: and bl, r14b
    rbx = t327;

    // 0x1410f8d11: or bl, cl
    rbx = t328;

    // 0x1410f8d13: xor bl, al
    rbx = t329;

    // 0x1410f8d15: movzx eax, bl
    rax = t330;

    // 0x1410f8d18: shl rax, 0x3f
    rax = t331;

    // 0x1410f8d1c: btr rdx, 0x3f
    rdx = t332;

    // 0x1410f8d21: or rdx, rax
    rdx = t333;

    // 0x1410f8d24: mov rdi, qword ptr [rbp - 0xe8]
    rdi = v11625;

    // 0x1410f8d2b: sub rdi, rdx
    rdi = t334;

    // 0x1410f8d2e: mov rax, rdi
    rax = v13365;

    // 0x1410f8d31: mov r8, qword ptr [rbp - 0x98]
    r8 = v9442;

    // 0x1410f8d3c: mov rsi, qword ptr [rbp - 0xe0]
    rsi = v11661;

    // 0x1410f8d43: mov rcx, rsi
    rcx = v13381;

    // 0x1410f8d46: sub rcx, rdx
    rcx = t335;

    // 0x1410f8d49: add rdx, rax
    rdx = v13356;

    // 0x1410f8d4c: sub rcx, rax
    rcx = v13385;

    // 0x1410f8d4f: sub rdi, rax
    rdi = v13365;

    // 0x1410f8d52: mov rbx, qword ptr [rbp - 0x48]
    rbx = v12354;

    // 0x1410f8d5a: add rdx, rcx
    rdx = v13393;

    // 0x1410f8d5d: sub rdi, rcx
    rdi = v13409;

    // 0x1410f8d65: add rdi, rdx
    rdi = v13423;

    // 0x1410f8d70: mov rax, qword ptr [rbp - 0x78]
    rax = v9372;

    // 0x1410f8d74: mov rcx, qword ptr [rbp - 0xc8]
    rcx = v11657;

    // 0x1410f8d7b: sub rcx, rax
    rcx = v13464;

    // 0x1410f8d82: add rax, rcx
    rax = v13474;

    // 0x1410f8d85: mov rdx, rcx
    rdx = v13474;

    // 0x1410f8d88: mov rcx, qword ptr [rbp - 0x70]
    rcx = v11328;

    // 0x1410f8d8c: sub rcx, rax
    rcx = v13488;

    // 0x1410f8d8f: mov r13, qword ptr [rbp - 0x58]
    r13 = v12420;

    // 0x1410f8d97: mov rdi, qword ptr [rbp - 0x60]
    rdi = v11720;

    // 0x1410f8d9b: sub rdi, rax
    rdi = v13504;

    // 0x1410f8d9e: add rax, rcx
    rax = v13500;

    // 0x1410f8da1: sub rdi, rcx
    rdi = v13506;

    // 0x1410f8da4: add rcx, rdx
    rcx = v13486;

    // 0x1410f8da7: mov r11, qword ptr [rbp - 0x30]
    r11 = v12007;

    // 0x1410f8daf: add rax, rdi
    rax = v13540;

    // 0x1410f8db2: add rcx, rdi
    rcx = v13540;

    // 0x1410f8db8: mov r14, qword ptr [rbp - 0x28]
    r14 = v12163;

    // 0x1410f8dc0: add rcx, rax
    rcx = v13544;

    // 0x1410f8dcb: mov r9, qword ptr [rbp - 0x68]
    r9 = v11640;

    // 0x1410f8dcf: sub r9, rsi
    r9 = v13593;

    // 0x1410f8dd2: mov r10, rsi
    r10 = v13381;

    // 0x1410f8ddf: mov rdx, r8
    rdx = v13375;

    // 0x1410f8df8: add r10, rdx
    r10 = v13619;

    // 0x1410f8e05: mov r8, qword ptr [rbp - 0x90]
    r8 = v10396;

    // 0x1410f8e0f: sub rsi, r10
    rsi = v13635;

    // 0x1410f8e23: add rdx, rdi
    rdx = v13660;

    // 0x1410f8e26: sub r9, rdx
    r9 = v13595;

    // 0x1410f8e36: mov rsi, qword ptr [rbp - 0xa0]
    rsi = v10487;

    // 0x1410f8e3d: sub rsi, r10
    rsi = v13689;

    // 0x1410f8e47: sub rsi, rdi
    rsi = v13699;

    // 0x1410f8e4a: mov r8, r13
    r8 = v13498;

    // 0x1410f8e51: sub rsi, r8
    rsi = v13709;

    // 0x1410f8e54: mov rdi, rsi
    rdi = v13723;

    // 0x1410f8e64: add rdx, r8
    rdx = v13719;

    // 0x1410f8e67: sub r9, r8
    r9 = v13672;

    // 0x1410f8e6e: add rdx, rsi
    rdx = v13759;

    // 0x1410f8e71: sub r9, rsi
    r9 = v13751;

    // 0x1410f8e74: mov rsi, r9
    rsi = v13771;

    // 0x1410f8e7b: add rsi, rdx
    rsi = v13763;

    // 0x1410f8e90: add rdx, rcx
    rdx = v13804;

    // 0x1410f8e9b: sub rcx, rdx
    rcx = v13615;

    // 0x1410f8ea8: lea rsi, [rcx + r8]
    rsi = v13826;

    // 0x1410f8eb4: sub rcx, rsi
    rcx = v13818;

    // 0x1410f8ec1: add rdi, rcx
    rdi = v13842;

    // 0x1410f8ecc: sub rcx, rdi
    rcx = v13834;

    // 0x1410f8ecf: lea r9, [rcx + r8]
    r9 = v13826;

    // 0x1410f8edb: sub rcx, r9
    rcx = v13856;

    // 0x1410f8ee8: add r10, rcx
    r10 = v13878;

    // 0x1410f8eef: sub rcx, r10
    rcx = v13870;

    // 0x1410f8ef2: add rcx, r8
    rcx = v13826;

    // 0x1410f8ef9: add rax, qword ptr [rbp - 0x80]
    rax = v8903;

    // 0x1410f8efd: add rax, rdx
    rax = v13912;

    // 0x1410f8f00: add rax, rsi
    rax = v13920;

    // 0x1410f8f03: add rax, rdi
    rax = v13928;

    // 0x1410f8f06: add rax, r9
    rax = v13936;

    // 0x1410f8f09: add rax, r10
    rax = v13944;

    // 0x1410f8f0c: add rax, rcx
    rax = v13952;

    // 0x1410f8f26: pop rbp
    rbp = v8148;

    // 0x140445f70: mov rsp, r12
    rsp = v13237;

    // 0x14038d18e: mov rcx, qword ptr [rsp + 0x10]
    rcx = v13252;

    // 0x14038d193: movups xmm2, xmmword ptr [rsp + 0x18]
    zmm2 = 0x0;

    // 0x14038d198: movups xmm12, xmmword ptr [rsp + 0x28]
    zmm12 = 0x0;

    // 0x14038d19e: mov r8, qword ptr [rsp + 0x38]
    r8 = v13265;

    // 0x14038d1a3: movups xmm9, xmmword ptr [rsp + 0x40]
    zmm9 = 0x0;

    // 0x14038d1a9: mov r12, qword ptr [rsp + 0x50]
    r12 = v8157;

    // 0x14038d1ae: mov r14, qword ptr [rsp + 0x58]
    r14 = v8163;

    // 0x14038d1b3: movups xmm3, xmmword ptr [rsp + 0x60]
    zmm3 = 0x0;

    // 0x14038d1b8: movups xmm8, xmmword ptr [rsp + 0x70]
    zmm8 = 0x0;

    // 0x14038d1be: movups xmm5, xmmword ptr [rsp + 0x80]
    zmm5 = 0x0;

    // 0x14038d1c6: mov rsi, qword ptr [rsp + 0x90]
    rsi = v8154;

    // 0x14038d1ce: movups xmm15, xmmword ptr [rsp + 0xa0]
    zmm15 = 0x0;

    // 0x14038d1d7: movups xmm7, xmmword ptr [rsp + 0xb8]
    zmm7 = 0x0;

    // 0x14038d1df: movups xmm14, xmmword ptr [rsp + 0xd0]
    zmm14 = 0x0;

    // 0x14038d1e8: movups xmm6, xmmword ptr [rsp + 0xe0]
    zmm6 = 0x0;

    // 0x14038d1f0: mov r9, qword ptr [rsp + 0xf0]
    r9 = v13443;

    // 0x14038d1f8: mov rax, qword ptr [rsp + 0xf8]
    rax = v13574;

    // 0x14038d200: mov r13, qword ptr [rsp + 0x100]
    r13 = v8160;

    // 0x14038d208: mov r15, qword ptr [rsp + 0x108]
    r15 = v8166;

    // 0x14038d210: mov r11, qword ptr [rsp + 0x110]
    r11 = v7939;

    // 0x14038d218: movups xmm11, xmmword ptr [rsp + 0x118]
    zmm11 = 0x0;

    // 0x14038d221: mov rbp, qword ptr [rsp + 0x128]
    rbp = v8148;

    // 0x14038d229: mov r10, qword ptr [rsp + 0x130]
    r10 = v7945;

    // 0x14038d231: movups xmm4, xmmword ptr [rsp + 0x138]
    zmm4 = 0x0;

    // 0x14038d239: movups xmm10, xmmword ptr [rsp + 0x148]
    zmm10 = 0x0;

    // 0x14038d242: mov rbx, qword ptr [rsp + 0x158]
    rbx = v8514;

    // 0x14038d24a: mov rdi, qword ptr [rsp + 0x160]
    rdi = v8151;

    // 0x14038d252: movups xmm0, xmmword ptr [rsp + 0x168]
    zmm0 = 0x0;

    // 0x14038d25a: mov rdx, qword ptr [rsp + 0x178]
    rdx = v13785;

    // 0x14038d262: movups xmm1, xmmword ptr [rsp + 0x180]
    zmm1 = 0x0;

    // 0x14038d26a: movups xmm13, xmmword ptr [rsp + 0x190]
    zmm13 = 0x0;

    // 0x14014ff78: mov rsi, r8
    rsi = v14018;

    // 0x14014ff7b: mov rax, rcx
    rax = v14012;

    // 0x14014ff88: mov r10, rsi
    r10 = v14146;

    // 0x14014ff8b: imul r10, r8
    r10 = t336;

    // 0x14014ff8f: mov rbx, r10
    rbx = v14154;

    // 0x14014ff92: shr rbx, 0x20
    rbx = t337;

    // 0x14014ff96: mov rcx, r10
    rcx = v14154;

    // 0x14014ff99: shr rcx, 0x3c
    rcx = t338;

    // 0x14014ff9d: shr rbx, cl
    rbx = t339;

    // 0x14014ffa0: mov rdi, rdx
    rdi = v14068;

    // 0x14014ffa3: xor rbx, r10
    rbx = t340;

    // 0x14014ffa6: imul rbx, r8
    rbx = t341;

    // 0x14014ffaa: xor rbx, rsi
    rbx = t342;

    // 0x14014ffb1: or rax, r9
    rax = v14042;

    // 0x14014ffbe: imul rcx, rbx
    rcx = t343;

    // 0x14014ffc9: neg rcx
    rcx = t344;

    // 0x14014ffcc: mov r8, qword ptr [rdx + rcx]
    r8 = 0x0;

    // 0x14014ffda: imul rdx, rbx
    rdx = t345;

    // 0x14014ffe8: xor rcx, rsi
    rcx = t346;

    // 0x14014ffeb: xor rcx, rdx
    rcx = t347;

    // 0x14014fff8: imul rdx, rbx
    rdx = t348;

    // 0x140150003: sub r9, rdx
    r9 = t349;

    // 0x140150006: mov rdx, rax
    rdx = v14210;

    // 0x140150009: call r9
    rsp = 0x7fff001fefa8;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint8_t*)0x7fff001fee4f = t350;
    *(uint8_t*)0x7fff001fee4e = t351;
    *(uint8_t*)0x7fff001fee4d = t352;
    *(uint8_t*)0x7fff001fee4c = t353;
    *(uint8_t*)0x7fff001fee4b = t354;
    *(uint8_t*)0x7fff001fee4a = t355;
    *(uint8_t*)0x7fff001fee49 = t356;
    *(uint64_t*)0x7fff001fee48 = v2048;

    // 0x14038d073: mov qword ptr [rsp + 0x38], r8
    *(uint8_t*)0x7fff001fee77 = t357;
    *(uint8_t*)0x7fff001fee76 = t358;
    *(uint8_t*)0x7fff001fee75 = t359;
    *(uint8_t*)0x7fff001fee74 = t360;
    *(uint8_t*)0x7fff001fee73 = t361;
    *(uint8_t*)0x7fff001fee72 = t362;
    *(uint8_t*)0x7fff001fee71 = t363;
    *(uint64_t*)0x7fff001fee70 = v2050;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t364;
    *(uint8_t*)0x7fff001fee96 = t365;
    *(uint8_t*)0x7fff001fee95 = t366;
    *(uint8_t*)0x7fff001fee94 = t367;
    *(uint8_t*)0x7fff001fee93 = t368;
    *(uint8_t*)0x7fff001fee92 = t369;
    *(uint8_t*)0x7fff001fee91 = t370;
    *(uint64_t*)0x7fff001fee90 = v2054;

    // 0x14038d09b: mov qword ptr [rsp + 0x90], rsi
    *(uint8_t*)0x7fff001feecf = t371;
    *(uint8_t*)0x7fff001feece = t372;
    *(uint8_t*)0x7fff001feecd = t373;
    *(uint8_t*)0x7fff001feecc = t374;
    *(uint8_t*)0x7fff001feecb = t375;
    *(uint8_t*)0x7fff001feeca = t376;
    *(uint8_t*)0x7fff001feec9 = t377;
    *(uint64_t*)0x7fff001feec8 = v2058;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint64_t*)0x7fff001feed0 = v2267;

    // 0x14038d0b8: push rax
    *(uint64_t*)0x7fff001fee30 = v2281;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint64_t*)0x7fff001feee8 = v2315;

    // 0x14038d171: push rax
    *(uint64_t*)0x7fff001fee28 = v2328;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t378;
    *(uint8_t*)0x7fff001fee26 = t379;
    *(uint8_t*)0x7fff001fee25 = t380;
    *(uint8_t*)0x7fff001fee24 = t381;
    *(uint8_t*)0x7fff001fee23 = t382;
    *(uint8_t*)0x7fff001fee22 = t383;
    *(uint8_t*)0x7fff001fee21 = t384;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint64_t*)0x7fff001fef00 = v2390;

    // 0x14038d0e8: mov qword ptr [rsp + 0xf0], r9
    *(uint8_t*)0x7fff001fef2f = t385;
    *(uint8_t*)0x7fff001fef2e = t386;
    *(uint8_t*)0x7fff001fef2d = t387;
    *(uint8_t*)0x7fff001fef2c = t388;
    *(uint8_t*)0x7fff001fef2b = t389;
    *(uint8_t*)0x7fff001fef2a = t390;
    *(uint8_t*)0x7fff001fef29 = t391;
    *(uint64_t*)0x7fff001fef28 = v2051;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v2406;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t392;
    *(uint8_t*)0x7fff001fef3e = t393;
    *(uint8_t*)0x7fff001fef3d = t394;
    *(uint8_t*)0x7fff001fef3c = t395;
    *(uint8_t*)0x7fff001fef3b = t396;
    *(uint8_t*)0x7fff001fef3a = t397;
    *(uint8_t*)0x7fff001fef39 = t398;
    *(uint64_t*)0x7fff001fef38 = v2053;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t399;
    *(uint8_t*)0x7fff001fef46 = t400;
    *(uint8_t*)0x7fff001fef45 = t401;
    *(uint8_t*)0x7fff001fef44 = t402;
    *(uint8_t*)0x7fff001fef43 = t403;
    *(uint8_t*)0x7fff001fef42 = t404;
    *(uint8_t*)0x7fff001fef41 = t405;
    *(uint64_t*)0x7fff001fef40 = v2055;

    // 0x14038d119: mov qword ptr [rsp + 0x128], rbp
    *(uint8_t*)0x7fff001fef67 = t406;
    *(uint8_t*)0x7fff001fef66 = t407;
    *(uint8_t*)0x7fff001fef65 = t408;
    *(uint8_t*)0x7fff001fef64 = t409;
    *(uint8_t*)0x7fff001fef63 = t410;
    *(uint8_t*)0x7fff001fef62 = t411;
    *(uint8_t*)0x7fff001fef61 = t412;
    *(uint64_t*)0x7fff001fef60 = v2057;

    // 0x14038d13a: mov qword ptr [rsp + 0x158], rbx
    *(uint8_t*)0x7fff001fef97 = t413;
    *(uint8_t*)0x7fff001fef96 = t414;
    *(uint8_t*)0x7fff001fef95 = t415;
    *(uint8_t*)0x7fff001fef94 = t416;
    *(uint8_t*)0x7fff001fef93 = t417;
    *(uint8_t*)0x7fff001fef92 = t418;
    *(uint8_t*)0x7fff001fef91 = t419;
    *(uint64_t*)0x7fff001fef90 = v2403;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t420;
    *(uint8_t*)0x7fff001fef9e = t421;
    *(uint8_t*)0x7fff001fef9d = t422;
    *(uint8_t*)0x7fff001fef9c = t423;
    *(uint8_t*)0x7fff001fef9b = t424;
    *(uint8_t*)0x7fff001fef9a = t425;
    *(uint8_t*)0x7fff001fef99 = t426;
    *(uint64_t*)0x7fff001fef98 = v2059;

    // 0x14038d152: mov qword ptr [rsp + 0x178], rdx
    *(uint8_t*)0x7fff001fefb7 = t427;
    *(uint8_t*)0x7fff001fefb6 = t428;
    *(uint8_t*)0x7fff001fefb5 = t429;
    *(uint8_t*)0x7fff001fefb4 = t430;
    *(uint8_t*)0x7fff001fefb3 = t431;
    *(uint8_t*)0x7fff001fefb2 = t432;
    *(uint8_t*)0x7fff001fefb1 = t433;
    *(uint64_t*)0x7fff001fefb0 = v2049;

    // 0x140401321: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1427d8fdc: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1427d8fed: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1410f7fa7: push rbp
    *(uint8_t*)0x7fff001fee37 = t406;
    *(uint8_t*)0x7fff001fee36 = t407;
    *(uint8_t*)0x7fff001fee35 = t408;
    *(uint8_t*)0x7fff001fee34 = t409;
    *(uint8_t*)0x7fff001fee33 = t410;
    *(uint8_t*)0x7fff001fee32 = t411;
    *(uint8_t*)0x7fff001fee31 = t412;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1410f7fca: mov qword ptr [rbp - 0x18], r12
    *(uint64_t*)0x7fff001fee18 = v2673;

    // 0x1410f7fe8: cmp rdx, rax
    *(bytes<0>*)<sym> = 0xdf6462682b86817;

    // 0x1410f7ffb: cmp rdx, rcx
    *(bytes<0>*)<sym> = 0xdf6462682b86818;

    // 0x1410f801c: mov qword ptr [rbp - 0x80], rsi
    *(uint64_t*)0x7fff001fedb0 = v2792;

    // 0x1410f8033: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0xf2ca901777569206;

    // 0x1410f805a: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = t434;
    *(uint8_t*)0x7fff001fee26 = t435;
    *(uint8_t*)0x7fff001fee25 = t436;
    *(uint8_t*)0x7fff001fee24 = t437;
    *(uint8_t*)0x7fff001fee23 = t438;
    *(uint8_t*)0x7fff001fee22 = t439;
    *(uint8_t*)0x7fff001fee21 = t440;
    *(uint64_t*)0x7fff001fee20 = v2967;

    // 0x1410f8185: cmp r14, rcx
    *(bytes<0>*)<sym> = 0x45a03dffded69163;

    // 0x1410f8195: mov qword ptr [rbp - 0x98], rcx
    *(uint64_t*)0x7fff001fed98 = v3331;

    // 0x1410f8244: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v2851;

    // 0x1410f825c: mov qword ptr [rbp - 0xc0], rbx
    *(uint64_t*)0x7fff001fed70 = v3570;

    // 0x1410f827b: mov qword ptr [rbp - 0x78], r12
    *(uint64_t*)0x7fff001fedb8 = v3261;

    // 0x1410f82b0: cmp r15, rcx
    *(bytes<0>*)<sym> = 0xeccda3b432c1cc81;

    // 0x1410f82e5: mov qword ptr [rbp - 0xb8], r13
    *(uint64_t*)0x7fff001fed78 = v3735;

    // 0x1410f83da: mov qword ptr [rbp - 0xb0], r10
    *(uint64_t*)0x7fff001fed80 = v4021;

    // 0x1410f83fb: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t441;
    *(uint8_t*)0x7fff001fedfe = t442;
    *(uint8_t*)0x7fff001fedfd = t443;
    *(uint8_t*)0x7fff001fedfc = t444;
    *(uint8_t*)0x7fff001fedfb = t445;
    *(uint8_t*)0x7fff001fedfa = t446;
    *(uint8_t*)0x7fff001fedf9 = t447;
    *(uint64_t*)0x7fff001fedf8 = v3819;

    // 0x1410f842e: cmp r11, rcx
    *(bytes<0>*)<sym> = t448;

    // 0x1410f8441: mov qword ptr [rbp - 0xa8], r12
    *(uint64_t*)0x7fff001fed88 = v4141;

    // 0x1410f847a: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v3809;

    // 0x1410f8484: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v4038;

    // 0x1410f8506: mov qword ptr [rbp - 0xa0], rdi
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
    *(bytes<0>*)<sym> = 0xe774381a35bcf3cc;

    // 0x1410f85c3: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v4619;

    // 0x1410f85f4: mov qword ptr [rbp - 0xf0], r8
    *(uint64_t*)0x7fff001fed40 = v4687;

    // 0x1410f8605: mov qword ptr [rbp - 0x90], r9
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
    *(uint64_t*)0x7fff001fedc0 = v5217;

    // 0x1410f881b: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f8823: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f8832: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t449;
    *(uint8_t*)0x7fff001fee2e = t450;
    *(uint8_t*)0x7fff001fee2d = t451;
    *(uint8_t*)0x7fff001fee2c = t452;
    *(uint8_t*)0x7fff001fee2b = t453;
    *(uint8_t*)0x7fff001fee2a = t454;
    *(uint8_t*)0x7fff001fee29 = t455;
    *(uint64_t*)0x7fff001fee28 = v5488;

    // 0x1410f883d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t456;
    *(uint8_t*)0x7fff001fee16 = t457;
    *(uint8_t*)0x7fff001fee15 = t458;
    *(uint8_t*)0x7fff001fee14 = t459;
    *(uint8_t*)0x7fff001fee13 = t460;
    *(uint8_t*)0x7fff001fee12 = t461;
    *(uint8_t*)0x7fff001fee11 = t462;
    *(uint64_t*)0x7fff001fee10 = v5501;

    // 0x1410f8848: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t463;
    *(uint8_t*)0x7fff001fed4e = t464;
    *(uint8_t*)0x7fff001fed4d = t465;
    *(uint8_t*)0x7fff001fed4c = t466;
    *(uint8_t*)0x7fff001fed4b = t467;
    *(uint8_t*)0x7fff001fed4a = t468;
    *(uint8_t*)0x7fff001fed49 = t469;
    *(uint64_t*)0x7fff001fed48 = v5514;

    // 0x1410f885d: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = t470;
    *(uint8_t*)0x7fff001fedce = t471;
    *(uint8_t*)0x7fff001fedcd = t472;
    *(uint8_t*)0x7fff001fedcc = t473;
    *(uint8_t*)0x7fff001fedcb = t474;
    *(uint8_t*)0x7fff001fedca = t475;
    *(uint8_t*)0x7fff001fedc9 = t476;
    *(uint64_t*)0x7fff001fedc8 = v5529;

    // 0x1410f8881: mov qword ptr [rbp - 0xe0], r8
    *(uint64_t*)0x7fff001fed50 = v5550;

    // 0x1410f889a: mov qword ptr [r8 + r9], r14
    *(uint8_t*)0x7fff001ff027 = 0x0;
    *(uint8_t*)0x7fff001ff026 = 0x0;
    *(uint8_t*)0x7fff001ff025 = 0x0;
    *(uint8_t*)0x7fff001ff024 = 0x0;
    *(uint8_t*)0x7fff001ff023 = 0x0;
    *(uint8_t*)0x7fff001ff022 = 0x0;
    *(uint8_t*)0x7fff001ff021 = 0x0;
    *(uint64_t*)0x7fff001ff020 = v5546;

    // 0x1410f88af: mov qword ptr [rbp - 0x60], r10
    *(uint64_t*)0x7fff001fedd0 = v5609;

    // 0x1410f88d4: mov qword ptr [rbp - 0xd8], rdx
    *(uint64_t*)0x7fff001fed58 = v5667;

    // 0x1410f89ab: mov qword ptr [rbp - 0x30], rdi
    *(uint64_t*)0x7fff001fee00 = v5896;

    // 0x1410f89f3: cmp r8, rcx
    *(bytes<0>*)<sym> = t477;

    // 0x1410f8a66: mov qword ptr [rbp - 0x50], rdx
    *(uint64_t*)0x7fff001fede0 = v6141;

    // 0x1410f8ac4: mov qword ptr [rbp - 0x48], rsi
    *(uint64_t*)0x7fff001fede8 = v6243;

    // 0x1410f8ae5: mov qword ptr [rbp - 0x58], rcx
    *(uint64_t*)0x7fff001fedd8 = v6309;

    // 0x1410f8af9: mov qword ptr [rbp - 0x28], r10
    *(uint64_t*)0x7fff001fee08 = v6052;

    // 0x1410f8b04: mov qword ptr [rbp - 0xd0], r12
    *(uint64_t*)0x7fff001fed60 = v6371;

    // 0x1410f8b5b: mov qword ptr [rbp - 0x40], rbx
    *(uint64_t*)0x7fff001fedf0 = v6483;

    // 0x1410f8b66: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t478;
    *(uint8_t*)0x7fff001fee2e = t479;
    *(uint8_t*)0x7fff001fee2d = t480;
    *(uint8_t*)0x7fff001fee2c = t481;
    *(uint8_t*)0x7fff001fee2b = t482;
    *(uint8_t*)0x7fff001fee2a = t483;
    *(uint8_t*)0x7fff001fee29 = t484;
    *(uint64_t*)0x7fff001fee28 = v6505;

    // 0x1410f8b6d: or eax, r15d
    *(bytes<0>*)<sym> = t485;

    // 0x1410f8b70: lea esi, [r14 + r15]
    *(bytes<0>*)<sym> = t485;

    // 0x1410f8b84: and edi, r11d
    *(bytes<0>*)<sym> = t486;

    // 0x1410f8b9e: lea r10d, [rcx + rdx]
    *(bytes<0>*)<sym> = t487;

    // 0x1410f8ba2: or ecx, edx
    *(bytes<0>*)<sym> = t487;

    // 0x1410f8ba6: cmp eax, edi
    *(bytes<0>*)<sym> = t488;

    // 0x1410f8bad: cmp esi, edi
    *(bytes<0>*)<sym> = t488;

    // 0x1410f8bb2: mov dword ptr [rbp - 0x10], eax
    *(uint32_t*)0x7fff001fee20 = t489;

    // 0x1410f8bb5: add r10d, ebx
    *(bytes<0>*)<sym> = t490;

    // 0x1410f8bb8: mov r9d, ebx
    *(bytes<0>*)<sym> = t491;

    // 0x1410f8bbe: sub r10d, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x1410f8bc1: sub r10d, eax
    *(bytes<0>*)<sym> = t493;

    // 0x1410f8bce: and ebx, r11d
    *(bytes<0>*)<sym> = t494;

    // 0x1410f8bd1: and edi, r11d
    *(bytes<0>*)<sym> = t495;

    // 0x1410f8bda: mov qword ptr [rbp - 0xc8], r14
    *(uint64_t*)0x7fff001fed68 = v5546;

    // 0x1410f8bf8: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t496;
    *(uint8_t*)0x7fff001fee16 = t497;
    *(uint8_t*)0x7fff001fee15 = t498;
    *(uint8_t*)0x7fff001fee14 = t499;
    *(uint8_t*)0x7fff001fee13 = t500;
    *(uint8_t*)0x7fff001fee12 = t501;
    *(uint8_t*)0x7fff001fee11 = t502;
    *(uint64_t*)0x7fff001fee10 = v6756;

    // 0x1410f8bfc: lea eax, [r10 + r13]
    *(bytes<0>*)<sym> = t503;

    // 0x1410f8c00: or r13d, r10d
    *(bytes<0>*)<sym> = t503;

    // 0x1410f8c06: cmp r8d, ebx
    *(bytes<0>*)<sym> = t504;

    // 0x1410f8c10: mov dword ptr [rbp - 0x84], r9d
    *(uint8_t*)0x7fff001fedac = t505;
    *(uint32_t*)0x7fff001fedac = v6661;

    // 0x1410f8c17: add edx, r9d
    *(bytes<0>*)<sym> = t506;

    // 0x1410f8c1d: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t507;

    // 0x1410f8c27: mov r8d, r9d
    *(bytes<0>*)<sym> = t508;

    // 0x1410f8c2a: and r8d, r14d
    *(bytes<0>*)<sym> = t509;

    // 0x1410f8c2d: or r8d, r10d
    *(bytes<0>*)<sym> = t510;

    // 0x1410f8c33: cmp edi, ebx
    *(bytes<0>*)<sym> = t511;

    // 0x1410f8c39: mov edi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t489;

    // 0x1410f8c3c: add ecx, edi
    *(bytes<0>*)<sym> = t512;

    // 0x1410f8c3e: neg ecx
    *(bytes<0>*)<sym> = t513;

    // 0x1410f8c42: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t514;

    // 0x1410f8c58: mov esi, ebx
    *(bytes<0>*)<sym> = t515;

    // 0x1410f8c5a: and esi, edi
    *(bytes<0>*)<sym> = t516;

    // 0x1410f8c5c: or esi, r14d
    *(bytes<0>*)<sym> = t517;

    // 0x1410f8c5f: add eax, r8d
    *(bytes<0>*)<sym> = t518;

    // 0x1410f8c64: and edi, r11d
    *(bytes<0>*)<sym> = t519;

    // 0x1410f8c67: sub eax, r13d
    *(bytes<0>*)<sym> = t520;

    // 0x1410f8c6a: sub eax, esi
    *(bytes<0>*)<sym> = t521;

    // 0x1410f8c6c: and r11d, eax
    *(bytes<0>*)<sym> = t522;

    // 0x1410f8c81: mov ecx, r15d
    *(bytes<0>*)<sym> = t523;

    // 0x1410f8c8c: cmp dword ptr [rbp - 0x88], edi
    *(bytes<0>*)<sym> = t524;

    // 0x1410f8cae: mov qword ptr [rax + rcx], r12
    *(uint64_t*)0x7fff001ff008 = v7052;

    // 0x1410f8cbc: add r8d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t525;

    // 0x1410f8cc0: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t526;

    // 0x1410f8cd3: cmp r11d, edi
    *(bytes<0>*)<sym> = t527;

    // 0x1410f8cde: mov qword ptr [r12], r15
    *(uint64_t*)0x7fff001fee40 = v7128;

    // 0x1410f8ce9: mov qword ptr [r12 + 8], rcx
    *(uint64_t*)0x7fff001fee48 = v7141;

    // 0x1410f8cf2: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t528;
    *(uint8_t*)0x7fff001fee76 = t529;
    *(uint8_t*)0x7fff001fee75 = t530;
    *(uint8_t*)0x7fff001fee74 = t531;
    *(uint8_t*)0x7fff001fee73 = t532;
    *(uint8_t*)0x7fff001fee72 = t533;
    *(uint8_t*)0x7fff001fee71 = t534;
    *(uint64_t*)0x7fff001fee70 = v7154;

    // 0x1410f8d00: add esi, r13d
    *(bytes<0>*)<sym> = t535;

    // 0x1410f8d03: neg esi
    *(bytes<0>*)<sym> = t536;

    // 0x1410f8d05: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t537;

    // 0x1410f8d15: movzx eax, bl
    *(bytes<0>*)<sym> = t538;
    *(bytes<0>*)<sym> = t539;

    // 0x1410f8d68: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t540;
    *(uint8_t*)0x7fff001fef2e = t541;
    *(uint8_t*)0x7fff001fef2d = t542;
    *(uint8_t*)0x7fff001fef2c = t543;
    *(uint8_t*)0x7fff001fef2b = t544;
    *(uint8_t*)0x7fff001fef2a = t545;
    *(uint8_t*)0x7fff001fef29 = t546;
    *(uint64_t*)0x7fff001fef28 = v7332;

    // 0x1410f8dc3: mov qword ptr [r12 + 0xf0], rcx
    *(uint64_t*)0x7fff001fef30 = v7463;

    // 0x1410f8e7e: mov qword ptr [r12 + 0x170], rsi
    *(uint64_t*)0x7fff001fefb0 = v7674;

    // 0x14023c7b0: push r15
    *(uint8_t*)0x7fff001feff7 = t547;
    *(uint8_t*)0x7fff001feff6 = t548;
    *(uint8_t*)0x7fff001feff5 = t549;
    *(uint8_t*)0x7fff001feff4 = t550;
    *(uint8_t*)0x7fff001feff3 = t551;
    *(uint8_t*)0x7fff001feff2 = t552;
    *(uint8_t*)0x7fff001feff1 = t553;
    *(uint64_t*)0x7fff001feff0 = v7937;

    // 0x14023c7b2: push r14
    *(uint8_t*)0x7fff001fefef = t554;
    *(uint8_t*)0x7fff001fefee = t555;
    *(uint8_t*)0x7fff001fefed = t556;
    *(uint8_t*)0x7fff001fefec = t557;
    *(uint8_t*)0x7fff001fefeb = t558;
    *(uint8_t*)0x7fff001fefea = t559;
    *(uint8_t*)0x7fff001fefe9 = t560;
    *(uint64_t*)0x7fff001fefe8 = v7913;

    // 0x14023c7b4: push r13
    *(uint8_t*)0x7fff001fefe7 = t561;
    *(uint8_t*)0x7fff001fefe6 = t562;
    *(uint8_t*)0x7fff001fefe5 = t563;
    *(uint8_t*)0x7fff001fefe4 = t564;
    *(uint8_t*)0x7fff001fefe3 = t565;
    *(uint8_t*)0x7fff001fefe2 = t566;
    *(uint8_t*)0x7fff001fefe1 = t567;
    *(uint64_t*)0x7fff001fefe0 = v7935;

    // 0x14023c7b6: push r12
    *(uint64_t*)0x7fff001fefd8 = v7911;

    // 0x14023c7b8: push rsi
    *(uint8_t*)0x7fff001fefd7 = t568;
    *(uint8_t*)0x7fff001fefd6 = t569;
    *(uint8_t*)0x7fff001fefd5 = t570;
    *(uint8_t*)0x7fff001fefd4 = t571;
    *(uint8_t*)0x7fff001fefd3 = t572;
    *(uint8_t*)0x7fff001fefd2 = t573;
    *(uint8_t*)0x7fff001fefd1 = t574;
    *(uint64_t*)0x7fff001fefd0 = v7921;

    // 0x14023c7b9: push rdi
    *(uint8_t*)0x7fff001fefcf = t575;
    *(uint8_t*)0x7fff001fefce = t576;
    *(uint8_t*)0x7fff001fefcd = t577;
    *(uint8_t*)0x7fff001fefcc = t578;
    *(uint8_t*)0x7fff001fefcb = t579;
    *(uint8_t*)0x7fff001fefca = t580;
    *(uint8_t*)0x7fff001fefc9 = t581;
    *(uint64_t*)0x7fff001fefc8 = v7953;

    // 0x14023c7ba: push rbp
    *(uint8_t*)0x7fff001fefc7 = t582;
    *(uint8_t*)0x7fff001fefc6 = t583;
    *(uint8_t*)0x7fff001fefc5 = t584;
    *(uint8_t*)0x7fff001fefc4 = t585;
    *(uint8_t*)0x7fff001fefc3 = t586;
    *(uint8_t*)0x7fff001fefc2 = t587;
    *(uint8_t*)0x7fff001fefc1 = t588;
    *(uint64_t*)0x7fff001fefc0 = v7943;

    // 0x14023c7bb: push rbx
    *(uint8_t*)0x7fff001fefbf = t589;
    *(uint8_t*)0x7fff001fefbe = t590;
    *(uint8_t*)0x7fff001fefbd = t591;
    *(uint8_t*)0x7fff001fefbc = t592;
    *(uint8_t*)0x7fff001fefbb = t593;
    *(uint8_t*)0x7fff001fefba = t594;
    *(uint8_t*)0x7fff001fefb9 = t595;
    *(uint64_t*)0x7fff001fefb8 = v7951;

    // 0x14023c7e7: test r9, r9
    *(bytes<0>*)<sym> = v7931;

    // 0x14038d063: mov qword ptr [rsp + 0x10], rcx
    *(uint64_t*)0x7fff001fee48 = v8106;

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
    *(uint8_t*)0x7fff001fee77 = t596;
    *(uint8_t*)0x7fff001fee76 = t597;
    *(uint8_t*)0x7fff001fee75 = t598;
    *(uint8_t*)0x7fff001fee74 = t599;
    *(uint8_t*)0x7fff001fee73 = t600;
    *(uint8_t*)0x7fff001fee72 = t601;
    *(uint8_t*)0x7fff001fee71 = t602;
    *(uint64_t*)0x7fff001fee70 = v7907;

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
    *(uint64_t*)0x7fff001fee88 = v8157;

    // 0x14038d083: mov qword ptr [rsp + 0x58], r14
    *(uint8_t*)0x7fff001fee97 = t603;
    *(uint8_t*)0x7fff001fee96 = t604;
    *(uint8_t*)0x7fff001fee95 = t605;
    *(uint8_t*)0x7fff001fee94 = t606;
    *(uint8_t*)0x7fff001fee93 = t607;
    *(uint8_t*)0x7fff001fee92 = t608;
    *(uint8_t*)0x7fff001fee91 = t609;
    *(uint64_t*)0x7fff001fee90 = v8163;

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
    *(uint8_t*)0x7fff001feecf = t610;
    *(uint8_t*)0x7fff001feece = t611;
    *(uint8_t*)0x7fff001feecd = t612;
    *(uint8_t*)0x7fff001feecc = t613;
    *(uint8_t*)0x7fff001feecb = t614;
    *(uint8_t*)0x7fff001feeca = t615;
    *(uint8_t*)0x7fff001feec9 = t616;
    *(uint64_t*)0x7fff001feec8 = v8154;

    // 0x14038d0a3: push rax
    *(uint64_t*)0x7fff001fee30 = v8135;

    // 0x14038d0a6: mov qword ptr [rsp + 0xa0], rax
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint64_t*)0x7fff001feed0 = v8378;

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
    *(uint64_t*)0x7fff001fee30 = v8392;

    // 0x14038d0c1: mov qword ptr [rsp + 0xb8], rax
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x7f;
    *(uint8_t*)0x7fff001feeec = 0xff;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x1f;
    *(uint8_t*)0x7fff001feee9 = 0xf0;
    *(uint64_t*)0x7fff001feee8 = v8426;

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
    *(uint64_t*)0x7fff001fee28 = v8439;

    // 0x14038d172: push rbx
    *(uint8_t*)0x7fff001fee27 = t617;
    *(uint8_t*)0x7fff001fee26 = t618;
    *(uint8_t*)0x7fff001fee25 = t619;
    *(uint8_t*)0x7fff001fee24 = t620;
    *(uint8_t*)0x7fff001fee23 = t621;
    *(uint8_t*)0x7fff001fee22 = t622;
    *(uint8_t*)0x7fff001fee21 = t623;
    *(uint64_t*)0x7fff001fee20 = v8145;

    // 0x14038d183: mov qword ptr [rsp + 0xe0], rbx
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x0;
    *(uint8_t*)0x7fff001fef04 = 0x1;
    *(uint8_t*)0x7fff001fef03 = 0x40;
    *(uint8_t*)0x7fff001fef02 = 0x0;
    *(uint8_t*)0x7fff001fef01 = 0x3d;
    *(uint64_t*)0x7fff001fef00 = v8501;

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
    *(uint8_t*)0x7fff001fef2f = t624;
    *(uint8_t*)0x7fff001fef2e = t625;
    *(uint8_t*)0x7fff001fef2d = t626;
    *(uint8_t*)0x7fff001fef2c = t627;
    *(uint8_t*)0x7fff001fef2b = t628;
    *(uint8_t*)0x7fff001fef2a = t629;
    *(uint8_t*)0x7fff001fef29 = t630;
    *(uint64_t*)0x7fff001fef28 = v7931;

    // 0x14038d0f0: mov qword ptr [rsp + 0xf8], rax
    *(uint64_t*)0x7fff001fef30 = v8517;

    // 0x14038d0f8: mov qword ptr [rsp + 0x100], r13
    *(uint8_t*)0x7fff001fef3f = t631;
    *(uint8_t*)0x7fff001fef3e = t632;
    *(uint8_t*)0x7fff001fef3d = t633;
    *(uint8_t*)0x7fff001fef3c = t634;
    *(uint8_t*)0x7fff001fef3b = t635;
    *(uint8_t*)0x7fff001fef3a = t636;
    *(uint8_t*)0x7fff001fef39 = t637;
    *(uint64_t*)0x7fff001fef38 = v8160;

    // 0x14038d100: mov qword ptr [rsp + 0x108], r15
    *(uint8_t*)0x7fff001fef47 = t638;
    *(uint8_t*)0x7fff001fef46 = t639;
    *(uint8_t*)0x7fff001fef45 = t640;
    *(uint8_t*)0x7fff001fef44 = t641;
    *(uint8_t*)0x7fff001fef43 = t642;
    *(uint8_t*)0x7fff001fef42 = t643;
    *(uint8_t*)0x7fff001fef41 = t644;
    *(uint64_t*)0x7fff001fef40 = v8166;

    // 0x14038d108: mov qword ptr [rsp + 0x110], r11
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint64_t*)0x7fff001fef48 = v7939;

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
    *(uint8_t*)0x7fff001fef67 = t645;
    *(uint8_t*)0x7fff001fef66 = t646;
    *(uint8_t*)0x7fff001fef65 = t647;
    *(uint8_t*)0x7fff001fef64 = t648;
    *(uint8_t*)0x7fff001fef63 = t649;
    *(uint8_t*)0x7fff001fef62 = t650;
    *(uint8_t*)0x7fff001fef61 = t651;
    *(uint64_t*)0x7fff001fef60 = v8148;

    // 0x14038d121: mov qword ptr [rsp + 0x130], r10
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint64_t*)0x7fff001fef68 = v7945;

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
    *(uint8_t*)0x7fff001fef97 = t652;
    *(uint8_t*)0x7fff001fef96 = t653;
    *(uint8_t*)0x7fff001fef95 = t654;
    *(uint8_t*)0x7fff001fef94 = t655;
    *(uint8_t*)0x7fff001fef93 = t656;
    *(uint8_t*)0x7fff001fef92 = t657;
    *(uint8_t*)0x7fff001fef91 = t658;
    *(uint64_t*)0x7fff001fef90 = v8514;

    // 0x14038d142: mov qword ptr [rsp + 0x160], rdi
    *(uint8_t*)0x7fff001fef9f = t659;
    *(uint8_t*)0x7fff001fef9e = t660;
    *(uint8_t*)0x7fff001fef9d = t661;
    *(uint8_t*)0x7fff001fef9c = t662;
    *(uint8_t*)0x7fff001fef9b = t663;
    *(uint8_t*)0x7fff001fef9a = t664;
    *(uint8_t*)0x7fff001fef99 = t665;
    *(uint64_t*)0x7fff001fef98 = v8151;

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
    *(uint64_t*)0x7fff001fefb0 = v8113;

    // 0x14038d15a: movups xmmword ptr [rsp + 0x180], xmm1
    *(uint8_t*)0x7fff001fefc7 = 0x0;
    *(uint8_t*)0x7fff001fefc6 = 0x0;
    *(uint8_t*)0x7fff001fefc5 = 0x0;
    *(uint8_t*)0x7fff001fefc4 = 0x0;
    *(uint8_t*)0x7fff001fefc3 = 0x0;
    *(uint8_t*)0x7fff001fefc2 = 0x0;
    *(uint8_t*)0x7fff001fefc1 = 0x0;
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
    *(uint8_t*)0x7fff001fefcf = 0x0;
    *(uint8_t*)0x7fff001fefce = 0x0;
    *(uint8_t*)0x7fff001fefcd = 0x0;
    *(uint8_t*)0x7fff001fefcc = 0x0;
    *(uint8_t*)0x7fff001fefcb = 0x0;
    *(uint8_t*)0x7fff001fefca = 0x0;
    *(uint8_t*)0x7fff001fefc9 = 0x0;
    *(uint128_t*)0x7fff001fefc8 = 0x0;

    // 0x1403d6070: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v8788;

    // 0x14171f642: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v8821;

    // 0x14171f653: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v8842;

    // 0x1410f7fa7: push rbp
    *(uint8_t*)0x7fff001fee37 = t645;
    *(uint8_t*)0x7fff001fee36 = t646;
    *(uint8_t*)0x7fff001fee35 = t647;
    *(uint8_t*)0x7fff001fee34 = t648;
    *(uint8_t*)0x7fff001fee33 = t649;
    *(uint8_t*)0x7fff001fee32 = t650;
    *(uint8_t*)0x7fff001fee31 = t651;
    *(uint64_t*)0x7fff001fee30 = v8148;

    // 0x1410f7fca: mov qword ptr [rbp - 0x18], r12
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x7f;
    *(uint8_t*)0x7fff001fee1c = 0xff;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x1f;
    *(uint8_t*)0x7fff001fee19 = 0xee;
    *(uint64_t*)0x7fff001fee18 = v8784;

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
    *(uint64_t*)0x7fff001fedb0 = v8903;

    // 0x1410f8033: cmp rdx, rsi
    *(bytes<0>*)<sym> = 0xa67f65676e08d9be;

    // 0x1410f805a: mov qword ptr [rbp - 0x10], r10
    *(uint8_t*)0x7fff001fee27 = 0xfd;
    *(uint8_t*)0x7fff001fee26 = 0x25;
    *(uint8_t*)0x7fff001fee25 = 0xf;
    *(uint8_t*)0x7fff001fee24 = 0x97;
    *(uint64_t*)0x7fff001fee20 = v9078;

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
    *(uint64_t*)0x7fff001fed98 = v9442;

    // 0x1410f8244: mov qword ptr [rbp - 0x70], rax
    *(uint64_t*)0x7fff001fedc0 = v8962;

    // 0x1410f825c: mov qword ptr [rbp - 0xc0], rbx
    *(uint8_t*)0x7fff001fed77 = 0x0;
    *(uint8_t*)0x7fff001fed76 = 0x0;
    *(uint8_t*)0x7fff001fed75 = 0x0;
    *(uint8_t*)0x7fff001fed74 = 0x0;
    *(uint8_t*)0x7fff001fed73 = 0x0;
    *(uint8_t*)0x7fff001fed72 = 0x0;
    *(uint8_t*)0x7fff001fed71 = 0x0;
    *(uint64_t*)0x7fff001fed70 = v9681;

    // 0x1410f827b: mov qword ptr [rbp - 0x78], r12
    *(uint8_t*)0x7fff001fedbf = 0x0;
    *(uint8_t*)0x7fff001fedbe = 0x0;
    *(uint8_t*)0x7fff001fedbd = 0x0;
    *(uint8_t*)0x7fff001fedbc = 0x0;
    *(uint8_t*)0x7fff001fedbb = 0x0;
    *(uint8_t*)0x7fff001fedba = 0x0;
    *(uint8_t*)0x7fff001fedb9 = 0x0;
    *(uint64_t*)0x7fff001fedb8 = v9372;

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
    *(uint64_t*)0x7fff001fed78 = v9846;

    // 0x1410f83da: mov qword ptr [rbp - 0xb0], r10
    *(uint8_t*)0x7fff001fed87 = 0x0;
    *(uint8_t*)0x7fff001fed86 = 0x0;
    *(uint8_t*)0x7fff001fed85 = 0x0;
    *(uint8_t*)0x7fff001fed84 = 0x0;
    *(uint8_t*)0x7fff001fed83 = 0x0;
    *(uint8_t*)0x7fff001fed82 = 0x0;
    *(uint8_t*)0x7fff001fed81 = 0x0;
    *(uint64_t*)0x7fff001fed80 = v10132;

    // 0x1410f83fb: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = t666;
    *(uint8_t*)0x7fff001fedfe = t667;
    *(uint8_t*)0x7fff001fedfd = t668;
    *(uint8_t*)0x7fff001fedfc = t669;
    *(uint8_t*)0x7fff001fedfb = t670;
    *(uint8_t*)0x7fff001fedfa = t671;
    *(uint8_t*)0x7fff001fedf9 = t672;
    *(uint64_t*)0x7fff001fedf8 = v9930;

    // 0x1410f842e: cmp r11, rcx
    *(bytes<0>*)<sym> = t673;

    // 0x1410f8441: mov qword ptr [rbp - 0xa8], r12
    *(uint8_t*)0x7fff001fed8f = 0x0;
    *(uint8_t*)0x7fff001fed8e = 0x0;
    *(uint8_t*)0x7fff001fed8d = 0x0;
    *(uint8_t*)0x7fff001fed8c = 0x0;
    *(uint8_t*)0x7fff001fed8b = 0x0;
    *(uint8_t*)0x7fff001fed8a = 0x0;
    *(uint8_t*)0x7fff001fed89 = 0x0;
    *(uint64_t*)0x7fff001fed88 = v10252;

    // 0x1410f847a: mov qword ptr [rbp - 0x40], r15
    *(uint64_t*)0x7fff001fedf0 = v9920;

    // 0x1410f8484: mov qword ptr [rbp - 0x48], r14
    *(uint64_t*)0x7fff001fede8 = v10149;

    // 0x1410f8506: mov qword ptr [rbp - 0xa0], rdi
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x7f;
    *(uint8_t*)0x7fff001fed94 = 0xff;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x1f;
    *(uint8_t*)0x7fff001fed91 = 0xf0;
    *(uint64_t*)0x7fff001fed90 = v10487;

    // 0x1410f852d: mov qword ptr [rbp - 0x68], rsi
    *(uint64_t*)0x7fff001fedc8 = v9030;

    // 0x1410f853b: mov qword ptr [rbp - 0x60], r8
    *(uint64_t*)0x7fff001fedd0 = v10556;

    // 0x1410f8594: mov qword ptr [rbp - 0x50], r14
    *(uint64_t*)0x7fff001fede0 = v10652;

    // 0x1410f859f: mov qword ptr [rbp - 0x30], rdx
    *(uint64_t*)0x7fff001fee00 = v10669;

    // 0x1410f85a9: mov qword ptr [rbp - 0x58], rax
    *(uint64_t*)0x7fff001fedd8 = v10690;

    // 0x1410f85bd: cmp r9, rdx
    *(bytes<0>*)<sym> = 0x9b290d6a2c6f3b84;

    // 0x1410f85c3: mov qword ptr [rbp - 0x28], rax
    *(uint64_t*)0x7fff001fee08 = v10730;

    // 0x1410f85f4: mov qword ptr [rbp - 0xf0], r8
    *(uint8_t*)0x7fff001fed47 = 0x3b;
    *(uint8_t*)0x7fff001fed46 = 0xde;
    *(uint8_t*)0x7fff001fed45 = 0x36;
    *(uint8_t*)0x7fff001fed44 = 0x93;
    *(uint8_t*)0x7fff001fed43 = 0x15;
    *(uint8_t*)0x7fff001fed42 = 0xe;
    *(uint8_t*)0x7fff001fed41 = 0xde;
    *(uint64_t*)0x7fff001fed40 = v10798;

    // 0x1410f8605: mov qword ptr [rbp - 0x90], r9
    *(uint8_t*)0x7fff001feda7 = 0x5b;
    *(uint8_t*)0x7fff001feda6 = 0x80;
    *(uint8_t*)0x7fff001feda5 = 0xe9;
    *(uint8_t*)0x7fff001feda4 = 0xc7;
    *(uint8_t*)0x7fff001feda3 = 0x81;
    *(uint8_t*)0x7fff001feda2 = 0x2e;
    *(uint8_t*)0x7fff001feda1 = 0xe;
    *(uint64_t*)0x7fff001feda0 = v10396;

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
    *(uint64_t*)0x7fff001fedc0 = v11328;

    // 0x1410f881b: cmp rsi, r9
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f8823: cmp r9, r8
    *(bytes<0>*)<sym> = 0x0;

    // 0x1410f8832: mov qword ptr [rbp - 8], rax
    *(uint8_t*)0x7fff001fee2f = t674;
    *(uint8_t*)0x7fff001fee2e = t675;
    *(uint8_t*)0x7fff001fee2d = t676;
    *(uint8_t*)0x7fff001fee2c = t677;
    *(uint8_t*)0x7fff001fee2b = t678;
    *(uint8_t*)0x7fff001fee2a = t679;
    *(uint8_t*)0x7fff001fee29 = t680;
    *(uint64_t*)0x7fff001fee28 = v11599;

    // 0x1410f883d: mov qword ptr [rbp - 0x20], rax
    *(uint8_t*)0x7fff001fee17 = t681;
    *(uint8_t*)0x7fff001fee16 = t682;
    *(uint8_t*)0x7fff001fee15 = t683;
    *(uint8_t*)0x7fff001fee14 = t684;
    *(uint8_t*)0x7fff001fee13 = t685;
    *(uint8_t*)0x7fff001fee12 = t686;
    *(uint8_t*)0x7fff001fee11 = t687;
    *(uint64_t*)0x7fff001fee10 = v11612;

    // 0x1410f8848: mov qword ptr [rbp - 0xe8], rax
    *(uint8_t*)0x7fff001fed4f = t688;
    *(uint8_t*)0x7fff001fed4e = t689;
    *(uint8_t*)0x7fff001fed4d = t690;
    *(uint8_t*)0x7fff001fed4c = t691;
    *(uint8_t*)0x7fff001fed4b = t692;
    *(uint8_t*)0x7fff001fed4a = t693;
    *(uint8_t*)0x7fff001fed49 = t694;
    *(uint64_t*)0x7fff001fed48 = v11625;

    // 0x1410f885d: mov qword ptr [rbp - 0x68], r9
    *(uint8_t*)0x7fff001fedcf = 0x0;
    *(uint8_t*)0x7fff001fedce = 0x0;
    *(uint8_t*)0x7fff001fedcd = 0x0;
    *(uint8_t*)0x7fff001fedcc = 0x0;
    *(uint8_t*)0x7fff001fedcb = 0xb;
    *(uint8_t*)0x7fff001fedca = 0x2f;
    *(uint8_t*)0x7fff001fedc9 = 0x53;
    *(uint64_t*)0x7fff001fedc8 = v11640;

    // 0x1410f8881: mov qword ptr [rbp - 0xe0], r8
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint64_t*)0x7fff001fed50 = v11661;

    // 0x1410f889a: mov qword ptr [r8 + r9], r14
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v11657;

    // 0x1410f88af: mov qword ptr [rbp - 0x60], r10
    *(uint8_t*)0x7fff001fedd7 = 0x88;
    *(uint8_t*)0x7fff001fedd6 = 0xfe;
    *(uint8_t*)0x7fff001fedd5 = 0x3a;
    *(uint8_t*)0x7fff001fedd4 = 0x78;
    *(uint8_t*)0x7fff001fedd3 = 0x2c;
    *(uint8_t*)0x7fff001fedd2 = 0xac;
    *(uint8_t*)0x7fff001fedd1 = 0xb7;
    *(uint64_t*)0x7fff001fedd0 = v11720;

    // 0x1410f88d4: mov qword ptr [rbp - 0xd8], rdx
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x1;
    *(uint8_t*)0x7fff001fed5b = 0x40;
    *(uint8_t*)0x7fff001fed5a = 0x14;
    *(uint8_t*)0x7fff001fed59 = 0xff;
    *(uint64_t*)0x7fff001fed58 = v11778;

    // 0x1410f89ab: mov qword ptr [rbp - 0x30], rdi
    *(uint8_t*)0x7fff001fee07 = 0x0;
    *(uint8_t*)0x7fff001fee06 = 0x0;
    *(uint8_t*)0x7fff001fee05 = 0x0;
    *(uint8_t*)0x7fff001fee04 = 0x0;
    *(uint8_t*)0x7fff001fee03 = 0x0;
    *(uint8_t*)0x7fff001fee02 = 0x0;
    *(uint8_t*)0x7fff001fee01 = 0x0;
    *(uint64_t*)0x7fff001fee00 = v12007;

    // 0x1410f89f3: cmp r8, rcx
    *(bytes<0>*)<sym> = t695;

    // 0x1410f8a66: mov qword ptr [rbp - 0x50], rdx
    *(uint8_t*)0x7fff001fede7 = 0x32;
    *(uint8_t*)0x7fff001fede6 = 0x81;
    *(uint8_t*)0x7fff001fede5 = 0xb5;
    *(uint8_t*)0x7fff001fede4 = 0x95;
    *(uint8_t*)0x7fff001fede3 = 0xff;
    *(uint8_t*)0x7fff001fede2 = 0x18;
    *(uint8_t*)0x7fff001fede1 = 0xb4;
    *(uint64_t*)0x7fff001fede0 = v12252;

    // 0x1410f8ac4: mov qword ptr [rbp - 0x48], rsi
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v12354;

    // 0x1410f8ae5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = 0x0;
    *(uint8_t*)0x7fff001fedde = 0x0;
    *(uint8_t*)0x7fff001feddd = 0x0;
    *(uint8_t*)0x7fff001feddc = 0x0;
    *(uint8_t*)0x7fff001feddb = 0x0;
    *(uint8_t*)0x7fff001fedda = 0x0;
    *(uint8_t*)0x7fff001fedd9 = 0x0;
    *(uint64_t*)0x7fff001fedd8 = v12420;

    // 0x1410f8af9: mov qword ptr [rbp - 0x28], r10
    *(uint8_t*)0x7fff001fee0f = 0x0;
    *(uint8_t*)0x7fff001fee0e = 0x0;
    *(uint8_t*)0x7fff001fee0d = 0x0;
    *(uint8_t*)0x7fff001fee0c = 0x0;
    *(uint8_t*)0x7fff001fee0b = 0x0;
    *(uint8_t*)0x7fff001fee0a = 0x0;
    *(uint8_t*)0x7fff001fee09 = 0x0;
    *(uint64_t*)0x7fff001fee08 = v12163;

    // 0x1410f8b04: mov qword ptr [rbp - 0xd0], r12
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint8_t*)0x7fff001fed63 = 0x0;
    *(uint8_t*)0x7fff001fed62 = 0x0;
    *(uint8_t*)0x7fff001fed61 = 0x0;
    *(uint64_t*)0x7fff001fed60 = v12482;

    // 0x1410f8b5b: mov qword ptr [rbp - 0x40], rbx
    *(uint8_t*)0x7fff001fedf7 = 0x0;
    *(uint8_t*)0x7fff001fedf6 = 0x0;
    *(uint8_t*)0x7fff001fedf5 = 0x0;
    *(uint8_t*)0x7fff001fedf4 = 0x0;
    *(uint8_t*)0x7fff001fedf3 = 0x0;
    *(uint8_t*)0x7fff001fedf2 = 0x0;
    *(uint8_t*)0x7fff001fedf1 = 0x0;
    *(uint64_t*)0x7fff001fedf0 = v12594;

    // 0x1410f8b66: mov qword ptr [rbp - 8], rsi
    *(uint8_t*)0x7fff001fee2f = t696;
    *(uint8_t*)0x7fff001fee2e = t697;
    *(uint8_t*)0x7fff001fee2d = t698;
    *(uint8_t*)0x7fff001fee2c = t699;
    *(uint8_t*)0x7fff001fee2b = t700;
    *(uint8_t*)0x7fff001fee2a = t701;
    *(uint8_t*)0x7fff001fee29 = t702;
    *(uint64_t*)0x7fff001fee28 = v12616;

    // 0x1410f8b6d: or eax, r15d
    *(bytes<0>*)<sym> = t703;

    // 0x1410f8b70: lea esi, [r14 + r15]
    *(bytes<0>*)<sym> = t703;

    // 0x1410f8b84: and edi, r11d
    *(bytes<0>*)<sym> = t704;

    // 0x1410f8b9e: lea r10d, [rcx + rdx]
    *(bytes<0>*)<sym> = t705;

    // 0x1410f8ba2: or ecx, edx
    *(bytes<0>*)<sym> = t705;

    // 0x1410f8ba6: cmp eax, edi
    *(bytes<0>*)<sym> = t706;

    // 0x1410f8bad: cmp esi, edi
    *(bytes<0>*)<sym> = t706;

    // 0x1410f8bb2: mov dword ptr [rbp - 0x10], eax
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint32_t*)0x7fff001fee20 = t707;

    // 0x1410f8bb5: add r10d, ebx
    *(bytes<0>*)<sym> = t708;

    // 0x1410f8bb8: mov r9d, ebx
    *(bytes<0>*)<sym> = t709;

    // 0x1410f8bbe: sub r10d, ecx
    *(bytes<0>*)<sym> = t710;

    // 0x1410f8bc1: sub r10d, eax
    *(bytes<0>*)<sym> = t711;

    // 0x1410f8bce: and ebx, r11d
    *(bytes<0>*)<sym> = t712;

    // 0x1410f8bd1: and edi, r11d
    *(bytes<0>*)<sym> = t713;

    // 0x1410f8bda: mov qword ptr [rbp - 0xc8], r14
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x0;
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint64_t*)0x7fff001fed68 = v11657;

    // 0x1410f8beb: mov dword ptr [rbp - 0x88], eax
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint8_t*)0x7fff001feda8 = 0x0;
    *(uint32_t*)0x7fff001feda8 = 0x0;

    // 0x1410f8bf8: mov qword ptr [rbp - 0x20], r10
    *(uint8_t*)0x7fff001fee17 = t714;
    *(uint8_t*)0x7fff001fee16 = t715;
    *(uint8_t*)0x7fff001fee15 = t716;
    *(uint8_t*)0x7fff001fee14 = t717;
    *(uint8_t*)0x7fff001fee13 = t718;
    *(uint8_t*)0x7fff001fee12 = t719;
    *(uint8_t*)0x7fff001fee11 = t720;
    *(uint64_t*)0x7fff001fee10 = v12867;

    // 0x1410f8bfc: lea eax, [r10 + r13]
    *(bytes<0>*)<sym> = t721;

    // 0x1410f8c00: or r13d, r10d
    *(bytes<0>*)<sym> = t721;

    // 0x1410f8c06: cmp r8d, ebx
    *(bytes<0>*)<sym> = t722;

    // 0x1410f8c10: mov dword ptr [rbp - 0x84], r9d
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = t723;
    *(uint32_t*)0x7fff001fedac = v12772;

    // 0x1410f8c17: add edx, r9d
    *(bytes<0>*)<sym> = t724;

    // 0x1410f8c1d: test edx, 0x1fffff
    *(bytes<0>*)<sym> = t725;

    // 0x1410f8c27: mov r8d, r9d
    *(bytes<0>*)<sym> = t726;

    // 0x1410f8c2a: and r8d, r14d
    *(bytes<0>*)<sym> = t727;

    // 0x1410f8c2d: or r8d, r10d
    *(bytes<0>*)<sym> = t728;

    // 0x1410f8c33: cmp edi, ebx
    *(bytes<0>*)<sym> = t729;

    // 0x1410f8c39: mov edi, dword ptr [rbp - 0x10]
    *(bytes<0>*)<sym> = t707;

    // 0x1410f8c3c: add ecx, edi
    *(bytes<0>*)<sym> = t730;

    // 0x1410f8c3e: neg ecx
    *(bytes<0>*)<sym> = t731;

    // 0x1410f8c42: test ecx, 0x1fffff
    *(bytes<0>*)<sym> = t732;

    // 0x1410f8c58: mov esi, ebx
    *(bytes<0>*)<sym> = t733;

    // 0x1410f8c5a: and esi, edi
    *(bytes<0>*)<sym> = t734;

    // 0x1410f8c5c: or esi, r14d
    *(bytes<0>*)<sym> = t735;

    // 0x1410f8c5f: add eax, r8d
    *(bytes<0>*)<sym> = t736;

    // 0x1410f8c64: and edi, r11d
    *(bytes<0>*)<sym> = t737;

    // 0x1410f8c67: sub eax, r13d
    *(bytes<0>*)<sym> = t738;

    // 0x1410f8c6a: sub eax, esi
    *(bytes<0>*)<sym> = t739;

    // 0x1410f8c6c: and r11d, eax
    *(bytes<0>*)<sym> = t740;

    // 0x1410f8c81: mov ecx, r15d
    *(bytes<0>*)<sym> = t741;

    // 0x1410f8c8c: cmp dword ptr [rbp - 0x88], edi
    *(bytes<0>*)<sym> = t742;

    // 0x1410f8cae: mov qword ptr [rax + rcx], r12
    *(uint8_t*)0x7fff001ff00f = 0x0;
    *(uint8_t*)0x7fff001ff00e = 0x0;
    *(uint8_t*)0x7fff001ff00d = 0x0;
    *(uint8_t*)0x7fff001ff00c = 0x1;
    *(uint8_t*)0x7fff001ff00b = 0x40;
    *(uint8_t*)0x7fff001ff00a = 0x14;
    *(uint8_t*)0x7fff001ff009 = 0xff;
    *(uint64_t*)0x7fff001ff008 = v13163;

    // 0x1410f8cbc: add r8d, dword ptr [rbp - 0x20]
    *(bytes<0>*)<sym> = t743;

    // 0x1410f8cc0: test r8d, 0x1fffff
    *(bytes<0>*)<sym> = t744;

    // 0x1410f8cd3: cmp r11d, edi
    *(bytes<0>*)<sym> = t745;

    // 0x1410f8cde: mov qword ptr [r12], r15
    *(uint8_t*)0x7fff001fee47 = 0x32;
    *(uint8_t*)0x7fff001fee46 = 0x81;
    *(uint8_t*)0x7fff001fee45 = 0xb5;
    *(uint8_t*)0x7fff001fee44 = 0x95;
    *(uint8_t*)0x7fff001fee43 = 0xff;
    *(uint8_t*)0x7fff001fee42 = 0x18;
    *(uint8_t*)0x7fff001fee41 = 0xb4;
    *(uint64_t*)0x7fff001fee40 = v13239;

    // 0x1410f8ce9: mov qword ptr [r12 + 8], rcx
    *(uint8_t*)0x7fff001fee4f = 0x0;
    *(uint8_t*)0x7fff001fee4e = 0x0;
    *(uint8_t*)0x7fff001fee4d = 0x0;
    *(uint8_t*)0x7fff001fee4c = 0x0;
    *(uint8_t*)0x7fff001fee4b = 0x0;
    *(uint8_t*)0x7fff001fee4a = 0x0;
    *(uint8_t*)0x7fff001fee49 = 0x0;
    *(uint64_t*)0x7fff001fee48 = v13252;

    // 0x1410f8cf2: mov qword ptr [r12 + 0x30], rcx
    *(uint8_t*)0x7fff001fee77 = t746;
    *(uint8_t*)0x7fff001fee76 = t747;
    *(uint8_t*)0x7fff001fee75 = t748;
    *(uint8_t*)0x7fff001fee74 = t749;
    *(uint8_t*)0x7fff001fee73 = t750;
    *(uint8_t*)0x7fff001fee72 = t751;
    *(uint8_t*)0x7fff001fee71 = t752;
    *(uint64_t*)0x7fff001fee70 = v13265;

    // 0x1410f8d00: add esi, r13d
    *(bytes<0>*)<sym> = t753;

    // 0x1410f8d03: neg esi
    *(bytes<0>*)<sym> = t754;

    // 0x1410f8d05: test esi, 0x1fffff
    *(bytes<0>*)<sym> = t755;

    // 0x1410f8d15: movzx eax, bl
    *(bytes<0>*)<sym> = t756;
    *(bytes<0>*)<sym> = t757;

    // 0x1410f8d68: mov qword ptr [r12 + 0xe8], rdi
    *(uint8_t*)0x7fff001fef2f = t758;
    *(uint8_t*)0x7fff001fef2e = t759;
    *(uint8_t*)0x7fff001fef2d = t760;
    *(uint8_t*)0x7fff001fef2c = t761;
    *(uint8_t*)0x7fff001fef2b = t762;
    *(uint8_t*)0x7fff001fef2a = t763;
    *(uint8_t*)0x7fff001fef29 = t764;
    *(uint64_t*)0x7fff001fef28 = v13443;

    // 0x1410f8dc3: mov qword ptr [r12 + 0xf0], rcx
    *(uint8_t*)0x7fff001fef37 = 0x0;
    *(uint8_t*)0x7fff001fef36 = 0x0;
    *(uint8_t*)0x7fff001fef35 = 0x0;
    *(uint8_t*)0x7fff001fef34 = 0x0;
    *(uint8_t*)0x7fff001fef33 = 0x0;
    *(uint8_t*)0x7fff001fef32 = 0x0;
    *(uint8_t*)0x7fff001fef31 = 0x0;
    *(uint64_t*)0x7fff001fef30 = v13574;

    // 0x1410f8e7e: mov qword ptr [r12 + 0x170], rsi
    *(uint8_t*)0x7fff001fefb7 = 0x0;
    *(uint8_t*)0x7fff001fefb6 = 0x0;
    *(uint8_t*)0x7fff001fefb5 = 0x0;
    *(uint8_t*)0x7fff001fefb4 = 0x0;
    *(uint8_t*)0x7fff001fefb3 = 0x0;
    *(uint8_t*)0x7fff001fefb2 = 0x0;
    *(uint8_t*)0x7fff001fefb1 = 0x0;
    *(uint64_t*)0x7fff001fefb0 = v13785;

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
    *(uint8_t*)0x7fff001feff7 = t765;
    *(uint8_t*)0x7fff001feff6 = t766;
    *(uint8_t*)0x7fff001feff5 = t767;
    *(uint8_t*)0x7fff001feff4 = t768;
    *(uint8_t*)0x7fff001feff3 = t769;
    *(uint8_t*)0x7fff001feff2 = t770;
    *(uint8_t*)0x7fff001feff1 = t771;
    *(uint64_t*)0x7fff001feff0 = v14024;

    // 0x14014ff71: push rsi
    *(uint8_t*)0x7fff001fefef = t772;
    *(uint8_t*)0x7fff001fefee = t773;
    *(uint8_t*)0x7fff001fefed = t774;
    *(uint8_t*)0x7fff001fefec = t775;
    *(uint8_t*)0x7fff001fefeb = t776;
    *(uint8_t*)0x7fff001fefea = t777;
    *(uint8_t*)0x7fff001fefe9 = t778;
    *(uint64_t*)0x7fff001fefe8 = v14032;

    // 0x14014ff72: push rdi
    *(uint8_t*)0x7fff001fefe7 = t779;
    *(uint8_t*)0x7fff001fefe6 = t780;
    *(uint8_t*)0x7fff001fefe5 = t781;
    *(uint8_t*)0x7fff001fefe4 = t782;
    *(uint8_t*)0x7fff001fefe3 = t783;
    *(uint8_t*)0x7fff001fefe2 = t784;
    *(uint8_t*)0x7fff001fefe1 = t785;
    *(uint64_t*)0x7fff001fefe0 = v14064;

    // 0x14014ff73: push rbx
    *(uint8_t*)0x7fff001fefdf = t786;
    *(uint8_t*)0x7fff001fefde = t787;
    *(uint8_t*)0x7fff001fefdd = t788;
    *(uint8_t*)0x7fff001fefdc = t789;
    *(uint8_t*)0x7fff001fefdb = t790;
    *(uint8_t*)0x7fff001fefda = t791;
    *(uint8_t*)0x7fff001fefd9 = t792;
    *(uint64_t*)0x7fff001fefd8 = v14062;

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
    *(uint8_t*)0x0 = t793;
    *(uint8_t*)0x0 = t793;

    // 0x17d7a31d5cd24614: add byte ptr [rax], al
    *(uint8_t*)0x0 = t794;
    *(uint8_t*)0x0 = t794;

    // 0x17d7a31d5cd24616: add byte ptr [rax], al
    *(uint8_t*)0x0 = t795;
    *(uint8_t*)0x0 = t795;

    // 0x17d7a31d5cd24618: add byte ptr [rax], al
    *(uint8_t*)0x0 = t796;
    *(uint8_t*)0x0 = t796;

    // 0x17d7a31d5cd2461a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t797;
    *(uint8_t*)0x0 = t797;

    // 0x17d7a31d5cd2461c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t798;
    *(uint8_t*)0x0 = t798;

    // 0x17d7a31d5cd2461e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t799;
    *(uint8_t*)0x0 = t799;

    // 0x17d7a31d5cd24620: add byte ptr [rax], al
    *(uint8_t*)0x0 = t800;
    *(uint8_t*)0x0 = t800;

    // 0x17d7a31d5cd24622: add byte ptr [rax], al
    *(uint8_t*)0x0 = t801;
    *(uint8_t*)0x0 = t801;

    // 0x17d7a31d5cd24624: add byte ptr [rax], al
    *(uint8_t*)0x0 = t802;
    *(uint8_t*)0x0 = t802;

    // 0x17d7a31d5cd24626: add byte ptr [rax], al
    *(uint8_t*)0x0 = t803;
    *(uint8_t*)0x0 = t803;

    // 0x17d7a31d5cd24628: add byte ptr [rax], al
    *(uint8_t*)0x0 = t804;
    *(uint8_t*)0x0 = t804;

    // 0x17d7a31d5cd2462a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t805;
    *(uint8_t*)0x0 = t805;

    // 0x17d7a31d5cd2462c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t806;
    *(uint8_t*)0x0 = t806;

    // 0x17d7a31d5cd2462e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t807;
    *(uint8_t*)0x0 = t807;

    // 0x17d7a31d5cd24630: add byte ptr [rax], al
    *(uint8_t*)0x0 = t808;
    *(uint8_t*)0x0 = t808;

    // 0x17d7a31d5cd24632: add byte ptr [rax], al
    *(uint8_t*)0x0 = t809;
    *(uint8_t*)0x0 = t809;

    // 0x17d7a31d5cd24634: add byte ptr [rax], al
    *(uint8_t*)0x0 = t810;
    *(uint8_t*)0x0 = t810;

    // 0x17d7a31d5cd24636: add byte ptr [rax], al
    *(uint8_t*)0x0 = t811;
    *(uint8_t*)0x0 = t811;

    // 0x17d7a31d5cd24638: add byte ptr [rax], al
    *(uint8_t*)0x0 = t812;
    *(uint8_t*)0x0 = t812;

    // 0x17d7a31d5cd2463a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t813;
    *(uint8_t*)0x0 = t813;

    // 0x17d7a31d5cd2463c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t814;
    *(uint8_t*)0x0 = t814;

    // 0x17d7a31d5cd2463e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t815;
    *(uint8_t*)0x0 = t815;

    // 0x17d7a31d5cd24640: add byte ptr [rax], al
    *(uint8_t*)0x0 = t816;
    *(uint8_t*)0x0 = t816;

    // 0x17d7a31d5cd24642: add byte ptr [rax], al
    *(uint8_t*)0x0 = t817;
    *(uint8_t*)0x0 = t817;

    // 0x17d7a31d5cd24644: add byte ptr [rax], al
    *(uint8_t*)0x0 = t818;
    *(uint8_t*)0x0 = t818;

    // 0x17d7a31d5cd24646: add byte ptr [rax], al
    *(uint8_t*)0x0 = t819;
    *(uint8_t*)0x0 = t819;

    // 0x17d7a31d5cd24648: add byte ptr [rax], al
    *(uint8_t*)0x0 = t820;
    *(uint8_t*)0x0 = t820;

    // 0x17d7a31d5cd2464a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t821;
    *(uint8_t*)0x0 = t821;

    // 0x17d7a31d5cd2464c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t822;
    *(uint8_t*)0x0 = t822;

    // 0x17d7a31d5cd2464e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t823;
    *(uint8_t*)0x0 = t823;

    // 0x17d7a31d5cd24650: add byte ptr [rax], al
    *(uint8_t*)0x0 = t824;
    *(uint8_t*)0x0 = t824;

    // 0x17d7a31d5cd24652: add byte ptr [rax], al
    *(uint8_t*)0x0 = t825;
    *(uint8_t*)0x0 = t825;

    // 0x17d7a31d5cd24654: add byte ptr [rax], al
    *(uint8_t*)0x0 = t826;
    *(uint8_t*)0x0 = t826;

    // 0x17d7a31d5cd24656: add byte ptr [rax], al
    *(uint8_t*)0x0 = t827;
    *(uint8_t*)0x0 = t827;

    // 0x17d7a31d5cd24658: add byte ptr [rax], al
    *(uint8_t*)0x0 = t828;
    *(uint8_t*)0x0 = t828;

    // 0x17d7a31d5cd2465a: add byte ptr [rax], al
    *(uint8_t*)0x0 = t829;
    *(uint8_t*)0x0 = t829;

    // 0x17d7a31d5cd2465c: add byte ptr [rax], al
    *(uint8_t*)0x0 = t830;
    *(uint8_t*)0x0 = t830;

    // 0x17d7a31d5cd2465e: add byte ptr [rax], al
    *(uint8_t*)0x0 = t831;
    *(uint8_t*)0x0 = t831;

    // 0x17d7a31d5cd24660: add byte ptr [rax], al
    *(uint8_t*)0x0 = t832;
    *(uint8_t*)0x0 = t832;

    // 0x17d7a31d5cd24662: add byte ptr [rax], al
    *(uint8_t*)0x0 = t833;
    *(uint8_t*)0x0 = t833;
```
