# Devirtualized pseudocode — chain bdll_1803d1755

## Chain metadata

| field | value |
|---|---|
| vmenter_va | `0x1803d1755` |
| seed | `0x60131a62bbf1e06a` |
| insns_emulated | `4000` |
| expected_insns | `2199` |
| halt_reason | `step_limit` |
| natural_exit_flag_from_chain | `True` |
| last_va | `0x92ccbf96d5f56cb3` |

## Optimizer stats

| metric | value |
|---|---|
| raw reg_writes | 1286 |
| raw mem_writes | 6652 |
| stmts after lifting | 2920 |
| constant-only writes before fold | 1463 |
| constant-only writes after fold  | 1463 |
| byte-stores coalesced | 147 |
| stmts killed by DCE | 844 |
| CSE duplicate RHS avoided | 69 |
| MBA rewrites applied | 0 |
| MBA rewrites failed  | 0 |
| z3 available | True |
| optimizer wall-sec | 3.46 |

## Final register state (meta.final_regs)

```
   rax = 0x92ccbf96d5f558c9
   rcx = 0x0
   rdx = 0x0
   r12 = 0x0
   r13 = 0x6e021eb838bd8285
   rsp = 0x7fff001fef18
   rip = 0x92ccbf96d5f56cb5
```

## CSE common sub-expressions

```
    t1 = (v2807 + v2792)
    t2 = (v3015 - v2999)
    t3 = (v3073 + v3058)
    t4 = (v3260 - v2999)
    t5 = (v3273 + v3073)
    t6 = (v3281 - v3210)
    t7 = (v2824 + v2999)
    t8 = (v3297 + v3210)
    t9 = zext<?>(v3340)
   t10 = zext<?>(v3343)
   t11 = zext<?>(v3351)
   t12 = zext<?>(v3354)
   t13 = (v3362 >> 0x1e)
   t14 = zext<?>(v3371)
   t15 = zext<?>(v3374)
   t16 = zext<?>(v3390)
   t17 = zext<?>(v3404)
   t18 = (v3405 << 0x1e)
   t19 = (v3355 | v3415)
   t20 = zext<?>(v3429)
   t21 = (v3437 >> 0x3c)
   t22 = concat(extract<63:8>(v3439), (extract<7:0>(v3439) + zext<?>(v3459)))
   t23 = zext<?>(v3658)
   t24 = (v3659 << 0x3c)
   t25 = (v3422 & v3668)
   t26 = (v3670 - v3258)
   t27 = (v3677 + v3661)
   t28 = zext<?>(v3723)
   t29 = zext<?>(v3728)
   t30 = zext<?>(v3736)
   t31 = zext<?>(v3739)
   t32 = zext<?>(v3748)
   t33 = concat(0x0, (((~(v3783) & ~(v3787)) == 1) ? 0x1 : 0x0))
   t34 = zext<?>(v3791)
   t35 = zext<?>(v3809)
   t36 = zext<?>(v3829)
   t37 = (v3830 << 0x1e)
   t38 = (v3749 | v3840)
   t39 = zext<?>(v3873)
   t40 = concat(0x0, (((~(v3883) & ~(v3887)) == 1) ? 0x1 : 0x0))
   t41 = concat(0x0, ((v3896 == 1) ? 0x1 : 0x0))
   t42 = concat(0x0, ((((~(v3783) & ~(v3787)) == 1) ? 0x1 : 0x0) & ((v3896 == 1) ? 0x1 : 0x0)))
   t43 = concat(0x0, (((((~(v3783) & ~(v3787)) == 1) ? 0x1 : 0x0) & ((v3896 == 1) ? 0x1 : 0x0)) | (((~(v3883) & ~(v3887)) == 1) ? 0x1 : 0x0)))
   t44 = zext<?>(v3922)
   t45 = concat(extract<63:8>(v3923), (((((((~(v3783) & ~(v3787)) == 1) ? 0x1 : 0x0) & ((v3896 == 1) ? 0x1 : 0x0)) | (((~(v3883) & ~(v3887)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3865)) + zext<?>(v3916)))
   t46 = zext<?>(v3934)
   t47 = (v3935 << 0x3c)
   t48 = (v3847 & v3944)
   t49 = (v3946 - v3953)
   t50 = (v3955 + v3937)
   t51 = concat(extract<63:8>(v3937), 0x0)
   t52 = zext<?>(v3981)
   t53 = zext<?>(v3990)
   t54 = zext<?>(v4040)
   t55 = zext<?>(v4056)
   t56 = (v4057 << 0x1e)
   t57 = (v4041 | v4067)
   t58 = zext<?>(v4081)
   t59 = zext<?>(v4097)
   t60 = concat(extract<63:8>(v4098), (((((((~(v3783) & ~(v3787)) == 1) ? 0x1 : 0x0) & ((v3896 == 1) ? 0x1 : 0x0)) | (((~(v3883) & ~(v3887)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3865)) + zext<?>(v4091)))
   t61 = zext<?>(v4109)
   t62 = (v4110 << 0x3c)
   t63 = (v4074 & v4119)
   t64 = (v4121 - v4128)
   t65 = (v4130 + v4112)
   t66 = zext<?>(v4166)
   t67 = zext<?>(v4175)
   t68 = concat(0x0, ((v4192 == 1) ? 0x1 : 0x0))
   t69 = zext<?>(v4200)
   t70 = (v4209 << 0x1e)
   t71 = (v4176 | v4211)
   t72 = concat(extract<63:8>(v4211), ((v4230 == 1) ? 0x1 : 0x0))
   t73 = concat(0x0, (((v4192 == 1) ? 0x1 : 0x0) & ((v4230 == 1) ? 0x1 : 0x0)))
   t74 = concat(0x0, ((((v4192 == 1) ? 0x1 : 0x0) & ((v4230 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3865)))
   t75 = concat(0x0, (((((v4192 == 1) ? 0x1 : 0x0) & ((v4230 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3865)) + (((((~(v3783) & ~(v3787)) == 1) ? 0x1 : 0x0) & ((v3896 == 1) ? 0x1 : 0x0)) | (((~(v3883) & ~(v3887)) == 1) ? 0x1 : 0x0))))
   t76 = zext<?>(v4258)
   t77 = (v4259 << 0x3c)
   t78 = (v4218 & v4119)
   t79 = (v4268 | v4261)
   t80 = (v4322 - v4275)
   t81 = (v4275 - v4282)
   t82 = (v4764 + v4332)
   t83 = zext<?>(v4797)
   t84 = zext<?>(v4802)
   t85 = zext<?>(v4812)
   t86 = zext<?>(v4821)
   t87 = concat(0x0, (((~(v4860) & ~(v4864)) == 1) ? 0x1 : 0x0))
   t88 = zext<?>(v4870)
   t89 = zext<?>(v4877)
   t90 = concat(0x0, ((v4894 == 1) ? 0x1 : 0x0))
   t91 = zext<?>(v4902)
   t92 = (v4905 << 0x1e)
   t93 = (v4822 | v4907)
   t94 = concat(0x0, (((~(v4923) & ~(v4927)) == 1) ? 0x1 : 0x0))
   t95 = concat(extract<63:8>(v4871), ((v4936 == 1) ? 0x1 : 0x0))
   t96 = concat(0x0, ((((~(v4860) & ~(v4864)) == 1) ? 0x1 : 0x0) & ((v4936 == 1) ? 0x1 : 0x0)))
   t97 = concat(0x0, (((((~(v4860) & ~(v4864)) == 1) ? 0x1 : 0x0) & ((v4936 == 1) ? 0x1 : 0x0)) | (((~(v4923) & ~(v4927)) == 1) ? 0x1 : 0x0)))
   t98 = concat(0x0, ((((((~(v4860) & ~(v4864)) == 1) ? 0x1 : 0x0) & ((v4936 == 1) ? 0x1 : 0x0)) | (((~(v4923) & ~(v4927)) == 1) ? 0x1 : 0x0)) + v3454))
   t99 = concat(0x0, ((v4967 == 1) ? 0x1 : 0x0))
  t100 = concat(0x0, (((v4894 == 1) ? 0x1 : 0x0) & ((v4967 == 1) ? 0x1 : 0x0)))
  t101 = concat(0x0, ((((v4894 == 1) ? 0x1 : 0x0) & ((v4967 == 1) ? 0x1 : 0x0)) + ((((((~(v4860) & ~(v4864)) == 1) ? 0x1 : 0x0) & ((v4936 == 1) ? 0x1 : 0x0)) | (((~(v4923) & ~(v4927)) == 1) ? 0x1 : 0x0)) + v3454)))
  t102 = zext<?>(v4987)
  t103 = (v4988 << 0x3c)
  t104 = (v4914 & v4997)
  t105 = (v4999 | v4990)
  t106 = (v5015 - v5006)
  t107 = (v5006 - v5029)
  t108 = (v5025 + v5031)
  t109 = zext<?>(v5051)
  t110 = zext<?>(v5054)
  t111 = zext<?>(v5065)
  t112 = concat(0x0, ((v5082 == 1) ? 0x1 : 0x0))
  t113 = zext<?>(v5090)
  t114 = (v5099 << 0x1e)
  t115 = (v5066 | v5101)
  t116 = concat(extract<63:8>(v5101), ((v5120 == 1) ? 0x1 : 0x0))
  t117 = concat(0x0, (((v5082 == 1) ? 0x1 : 0x0) & ((v5120 == 1) ? 0x1 : 0x0)))
  t118 = concat(0x0, ((((v5082 == 1) ? 0x1 : 0x0) & ((v5120 == 1) ? 0x1 : 0x0)) + ((((((~(v4860) & ~(v4864)) == 1) ? 0x1 : 0x0) & ((v4936 == 1) ? 0x1 : 0x0)) | (((~(v4923) & ~(v4927)) == 1) ? 0x1 : 0x0)) + v3454)))
  t119 = zext<?>(v5140)
  t120 = (v5141 << 0x3c)
  t121 = (v5108 & v4997)
  t122 = (v5150 | v5143)
  t123 = (v5166 - v5157)
  t124 = (v5157 - v5029)
  t125 = (v5241 + v5178)
  t126 = (v5361 + v5353)
  t127 = zext<?>(v5377)
  t128 = zext<?>(v5382)
  t129 = zext<?>(v5390)
  t130 = zext<?>(v5393)
  t131 = (v5403 >> 0x1e)
  t132 = zext<?>(v5414)
  t133 = zext<?>(v5417)
  t134 = zext<?>(v5433)
  t135 = (v5434 << 0x1e)
  t136 = (v5394 | v5444)
  t137 = zext<?>(v5458)
  t138 = (v5405 >> 0x3c)
  t139 = concat(extract<63:8>(v5466), (extract<7:0>(v5466) + zext<?>(v5475)))
  t140 = zext<?>(v5511)
  t141 = (v5512 << 0x3c)
  t142 = (v5451 & v5521)
  t143 = (v5523 | v5514)
  t144 = (v5537 - v5530)
  t145 = (v5353 - v5551)
  t146 = (v5553 + v5530)
  t147 = (v5561 - v5371)
  t148 = (v5569 + v5547)
  t149 = (v5344 + v5551)
  t150 = (v5585 + v5371)
  t151 = (v7074 - v3564)
  t152 = zext<?>(v7119)
  t153 = zext<?>(v7122)
  t154 = zext<?>(v7130)
  t155 = zext<?>(v7139)
  t156 = zext<?>(v7144)
  t157 = zext<?>(v7152)
  t158 = zext<?>(v7161)
  t159 = zext<?>(v7164)
  t160 = zext<?>(v7173)
  t161 = (v7181 >> 0x1e)
  t162 = (v7190 >> 0x1d)
  t163 = zext<?>(v7201)
  t164 = concat(0x0, ((v7218 == 1) ? 0x1 : 0x0))
  t165 = concat(0x0, (((~(v7235) & ~(v7239)) == 1) ? 0x1 : 0x0))
  t166 = zext<?>(v7243)
  t167 = zext<?>(v7254)
  t168 = zext<?>(v7259)
  t169 = zext<?>(v7268)
  t170 = (v7269 << 0x1e)
  t171 = (v7174 | v7279)
  t172 = zext<?>(v7293)
  t173 = zext<?>(v7301)
  t174 = (v7192 >> 0x3c)
  t175 = (v7309 >> 0x3b)
  t176 = concat(extract<63:8>(v7318), (extract<7:0>(v7318) & 0xc))
  t177 = concat(0x11d2eb, ((v7334 == 1) ? 0x1 : 0x0))
  t178 = concat(extract<63:8>(v7244), ((v7347 == 1) ? 0x1 : 0x0))
  t179 = concat(0x0, (((v7218 == 1) ? 0x1 : 0x0) & ((v7347 == 1) ? 0x1 : 0x0)))
  t180 = concat(0x0, ((((v7218 == 1) ? 0x1 : 0x0) & ((v7347 == 1) ? 0x1 : 0x0)) | ((v7334 == 1) ? 0x1 : 0x0)))
  t181 = zext<?>(v7365)
  t182 = zext<?>(v7373)
  t183 = concat(extract<63:8>(v7374), ((v7387 == 1) ? 0x1 : 0x0))
  t184 = concat(0x0, ((((~(v7235) & ~(v7239)) == 1) ? 0x1 : 0x0) & ((v7387 == 1) ? 0x1 : 0x0)))
  t185 = concat(0x0, (((~(v7400) & ~(v7404)) == 1) ? 0x1 : 0x0))
  t186 = concat(0x0, ((((~(v7400) & ~(v7404)) == 1) ? 0x1 : 0x0) | ((((~(v7235) & ~(v7239)) == 1) ? 0x1 : 0x0) & ((v7387 == 1) ? 0x1 : 0x0))))
  t187 = concat(0x0, (((((~(v7400) & ~(v7404)) == 1) ? 0x1 : 0x0) | ((((~(v7235) & ~(v7239)) == 1) ? 0x1 : 0x0) & ((v7387 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7318) & 0xc)))
  t188 = concat(0x0, (((((v7218 == 1) ? 0x1 : 0x0) & ((v7347 == 1) ? 0x1 : 0x0)) | ((v7334 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7311)))
  t189 = concat(0x0, ((((((v7218 == 1) ? 0x1 : 0x0) & ((v7347 == 1) ? 0x1 : 0x0)) | ((v7334 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7311)) - (((((~(v7400) & ~(v7404)) == 1) ? 0x1 : 0x0) | ((((~(v7235) & ~(v7239)) == 1) ? 0x1 : 0x0) & ((v7387 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7318) & 0xc))))
  t190 = concat(0x0, (((((((v7218 == 1) ? 0x1 : 0x0) & ((v7347 == 1) ? 0x1 : 0x0)) | ((v7334 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7311)) - (((((~(v7400) & ~(v7404)) == 1) ? 0x1 : 0x0) | ((((~(v7235) & ~(v7239)) == 1) ? 0x1 : 0x0) & ((v7387 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7318) & 0xc))) + 0x6))
  t191 = zext<?>(v7464)
  t192 = (v7465 << 0x3c)
  t193 = (v7286 & v7474)
  t194 = (v7476 | v7467)
  t195 = (v7505 - v7503)
  t196 = (v7527 - v7503)
  t197 = (v7550 + v7542)
  t198 = (v7787 & v7789)
  t199 = (v7791 + v7791)
  t200 = (v7779 + v7789)
  t201 = (v7806 - v7798)
  t202 = (v7818 >> 0x25)
  t203 = zext<?>(v7836)
  t204 = (v7846 & v7844)
  t205 = (v7808 & v7844)
  t206 = (v7789 >> 0x26)
  t207 = zext<?>(v7884)
  t208 = (v7810 & v7844)
  t209 = zext<?>(v7908)
  t210 = (v7909 << 0x26)
  t211 = (v7934 | v7893)
  t212 = (v7948 - v7941)
  t213 = (v7971 - v7941)
  t214 = (v7995 + v7987)
  t215 = (v8129 * v8098)
  t216 = (v8135 - v8125)
  t217 = (v8185 + v7919)
  t218 = (v8187 + v8199)
  t219 = (v8227 + v8276)
  t220 = (v8332 & v8334)
  t221 = (v8322 + v8330)
  t222 = (v8343 & v8334)
  t223 = (v8352 >> 0x26)
  t224 = zext<?>(v8376)
  t225 = (v8377 << 0x26)
  t226 = (v8345 + v8404)
  t227 = (v8419 + v8412)
  t228 = (v8404 + v8330)
  t229 = (v8435 - v8443)
  t230 = (v8443 + v8301)
  t231 = (v8467 + v8459)
  t232 = (v8535 - v8537)
  t233 = -(v8389)
  t234 = (v8579 + v8602)
  t235 = (v8608 - v8615)
  t236 = (v8642 + v8634)
  t237 = zext<?>(v8652)
  t238 = zext<?>(v8689)
  t239 = concat(0x0, (((~(v8726) & ~(v8730)) == 1) ? 0x1 : 0x0))
  t240 = zext<?>(v8736)
  t241 = zext<?>(v8753)
  t242 = (v8745 << 0x1e)
  t243 = (v8690 | v8761)
  t244 = concat(0x0, v3454)
  t245 = concat(extract<63:8>(v8876), (((~(v8792) & ~(v8796)) == 1) ? 0x1 : 0x0))
  t246 = concat(0x7fff001fee, ((v8931 == 1) ? 0x1 : 0x0))
  t247 = concat(0x0, ((((~(v8726) & ~(v8730)) == 1) ? 0x1 : 0x0) & ((v8931 == 1) ? 0x1 : 0x0)))
  t248 = concat(0x0, (((((~(v8726) & ~(v8730)) == 1) ? 0x1 : 0x0) & ((v8931 == 1) ? 0x1 : 0x0)) | (((~(v8792) & ~(v8796)) == 1) ? 0x1 : 0x0)))
  t249 = concat(0x0, ((((((~(v8726) & ~(v8730)) == 1) ? 0x1 : 0x0) & ((v8931 == 1) ? 0x1 : 0x0)) | (((~(v8792) & ~(v8796)) == 1) ? 0x1 : 0x0)) + v3454))
  t250 = (v8768 & v8957)
  t251 = zext<?>(v8967)
  t252 = (v8968 << 0x3c)
  t253 = (v8959 | v8970)
  t254 = (v8984 * v8977)
  t255 = (v9000 - v8992)
  t256 = (v8986 - v9012)
  t257 = (v9130 & 0xffffffffffffff00)
  t258 = (v9139 | v9132)
  t259 = (v9148 * v9141)
  t260 = (v9154 * v9141)
  t261 = (v9128 + v9156)
  t262 = (v9156 - v9175)
  t263 = (v9167 - v9175)
  t264 = (v9175 + v9150)
  t265 = (v9853 * v9851)
  t266 = (v9859 >> 0x20)
  t267 = (v9868 >> 0x3c)
  t268 = (v9861 >> (zext<64>(extract<7:0>(v9870)) & 0x3f))
  t269 = (v9877 ^ v9855)
  t270 = (v9888 * v9851)
  t271 = (v9895 ^ v9845)
  t272 = (v9932 * v9899)
  t273 = -(v9934)
  t274 = (v9950 * v9899)
  t275 = -(v9952)
  t276 = (v9849 * v9899)
  t277 = -(v9985)
  t278 = (v9997 * v9899)
  t279 = (v10003 ^ v9845)
  t280 = (v10005 ^ v9999)
  t281 = (v9884 * v9899)
  t282 = (v10023 - v10019)
  t283 = extract<63:56>(v2059)
  t284 = extract<55:48>(v2059)
  t285 = extract<47:40>(v2059)
  t286 = extract<39:32>(v2059)
  t287 = extract<31:24>(v2059)
  t288 = extract<23:16>(v2059)
  t289 = extract<15:8>(v2059)
  t290 = extract<63:56>(v2050)
  t291 = extract<55:48>(v2050)
  t292 = extract<47:40>(v2050)
  t293 = extract<39:32>(v2050)
  t294 = extract<31:24>(v2050)
  t295 = extract<23:16>(v2050)
  t296 = extract<15:8>(v2050)
  t297 = extract<63:56>(v2056)
  t298 = extract<55:48>(v2056)
  t299 = extract<47:40>(v2056)
  t300 = extract<39:32>(v2056)
  t301 = extract<31:24>(v2056)
  t302 = extract<23:16>(v2056)
  t303 = extract<15:8>(v2056)
  t304 = extract<63:56>(v2048)
  t305 = extract<55:48>(v2048)
  t306 = extract<47:40>(v2048)
  t307 = extract<39:32>(v2048)
  t308 = extract<31:24>(v2048)
  t309 = extract<23:16>(v2048)
  t310 = extract<15:8>(v2048)
  t311 = extract<63:56>(v2049)
  t312 = extract<55:48>(v2049)
  t313 = extract<47:40>(v2049)
  t314 = extract<39:32>(v2049)
  t315 = extract<31:24>(v2049)
  t316 = extract<23:16>(v2049)
  t317 = extract<15:8>(v2049)
  t318 = extract<63:56>(v2055)
  t319 = extract<55:48>(v2055)
  t320 = extract<47:40>(v2055)
  t321 = extract<39:32>(v2055)
  t322 = extract<31:24>(v2055)
  t323 = extract<23:16>(v2055)
  t324 = extract<15:8>(v2055)
  t325 = extract<63:56>(v2054)
  t326 = extract<55:48>(v2054)
  t327 = extract<47:40>(v2054)
  t328 = extract<39:32>(v2054)
  t329 = extract<31:24>(v2054)
  t330 = extract<23:16>(v2054)
  t331 = extract<15:8>(v2054)
  t332 = extract<63:56>(v2051)
  t333 = extract<55:48>(v2051)
  t334 = extract<47:40>(v2051)
  t335 = extract<39:32>(v2051)
  t336 = extract<31:24>(v2051)
  t337 = extract<23:16>(v2051)
  t338 = extract<15:8>(v2051)
  t339 = extract<63:56>(v2247)
  t340 = extract<55:48>(v2247)
  t341 = extract<47:40>(v2247)
  t342 = extract<39:32>(v2247)
  t343 = extract<31:24>(v2247)
  t344 = extract<23:16>(v2247)
  t345 = extract<15:8>(v2247)
  t346 = extract<63:56>(v2058)
  t347 = extract<55:48>(v2058)
  t348 = extract<47:40>(v2058)
  t349 = extract<39:32>(v2058)
  t350 = extract<31:24>(v2058)
  t351 = extract<23:16>(v2058)
  t352 = extract<15:8>(v2058)
  t353 = extract<63:56>(v2053)
  t354 = extract<55:48>(v2053)
  t355 = extract<47:40>(v2053)
  t356 = extract<39:32>(v2053)
  t357 = extract<31:24>(v2053)
  t358 = extract<23:16>(v2053)
  t359 = extract<15:8>(v2053)
  t360 = extract<63:56>(v2057)
  t361 = extract<55:48>(v2057)
  t362 = extract<47:40>(v2057)
  t363 = extract<39:32>(v2057)
  t364 = extract<31:24>(v2057)
  t365 = extract<23:16>(v2057)
  t366 = extract<15:8>(v2057)
  t367 = extract<63:56>(v2807)
  t368 = extract<55:48>(v2807)
  t369 = extract<47:40>(v2807)
  t370 = extract<39:32>(v2807)
  t371 = extract<31:24>(v2807)
  t372 = extract<23:16>(v2807)
  t373 = extract<15:8>(v2807)
  t374 = extract<63:56>(v3050)
  t375 = extract<55:48>(v3050)
  t376 = extract<47:40>(v3050)
  t377 = extract<39:32>(v3050)
  t378 = extract<31:24>(v3050)
  t379 = extract<23:16>(v3050)
  t380 = extract<15:8>(v3050)
  t381 = extract<63:56>(v2999)
  t382 = extract<55:48>(v2999)
  t383 = extract<47:40>(v2999)
  t384 = extract<39:32>(v2999)
  t385 = extract<31:24>(v2999)
  t386 = extract<23:16>(v2999)
  t387 = extract<15:8>(v2999)
  t388 = extract<31:0>(v2792)
  t389 = (v3340 & 0x3fffffff)
  t390 = extract<31:0>((0x3c + v2792))
  t391 = (v3351 & 0x3fffffff)
  t392 = extract<31:0>(v3364)
  t393 = (v3371 & 0x3fffffff)
  t394 = (v3354 - v3343)
  t395 = extract<63:56>(v3364)
  t396 = extract<55:48>(v3364)
  t397 = extract<47:40>(v3364)
  t398 = extract<39:32>(v3364)
  t399 = extract<31:24>(v3364)
  t400 = extract<23:16>(v3364)
  t401 = extract<15:8>(v3364)
  t402 = (v3390 + zext<?>(v3384))
  t403 = (v3404 & 0x3fffffff)
  t404 = extract<63:56>(v3439)
  t405 = extract<55:48>(v3439)
  t406 = extract<47:40>(v3439)
  t407 = extract<39:32>(v3439)
  t408 = extract<31:24>(v3439)
  t409 = extract<23:16>(v3439)
  t410 = extract<15:8>(v3439)
  t411 = (v3429 - v3374)
  t412 = extract<63:56>(v3486)
  t413 = extract<55:48>(v3486)
  t414 = extract<47:40>(v3486)
  t415 = extract<39:32>(v3486)
  t416 = extract<31:24>(v3486)
  t417 = extract<23:16>(v3486)
  t418 = extract<15:8>(v3486)
  t419 = extract<63:56>(v3499)
  t420 = extract<55:48>(v3499)
  t421 = extract<47:40>(v3499)
  t422 = extract<39:32>(v3499)
  t423 = extract<31:24>(v3499)
  t424 = extract<23:16>(v3499)
  t425 = extract<15:8>(v3499)
  t426 = extract<63:56>(v3525)
  t427 = extract<55:48>(v3525)
  t428 = extract<47:40>(v3525)
  t429 = extract<39:32>(v3525)
  t430 = extract<31:24>(v3525)
  t431 = extract<23:16>(v3525)
  t432 = extract<15:8>(v3525)
  t433 = extract<63:56>(v3538)
  t434 = extract<55:48>(v3538)
  t435 = extract<47:40>(v3538)
  t436 = extract<39:32>(v3538)
  t437 = extract<31:24>(v3538)
  t438 = extract<23:16>(v3538)
  t439 = extract<15:8>(v3538)
  t440 = extract<63:56>(v3551)
  t441 = extract<55:48>(v3551)
  t442 = extract<47:40>(v3551)
  t443 = extract<39:32>(v3551)
  t444 = extract<31:24>(v3551)
  t445 = extract<23:16>(v3551)
  t446 = extract<15:8>(v3551)
  t447 = extract<63:56>(v3564)
  t448 = extract<55:48>(v3564)
  t449 = extract<47:40>(v3564)
  t450 = extract<39:32>(v3564)
  t451 = extract<31:24>(v3564)
  t452 = extract<23:16>(v3564)
  t453 = extract<15:8>(v3564)
  t454 = extract<63:56>(v3590)
  t455 = extract<55:48>(v3590)
  t456 = extract<47:40>(v3590)
  t457 = extract<39:32>(v3590)
  t458 = extract<31:24>(v3590)
  t459 = extract<23:16>(v3590)
  t460 = extract<15:8>(v3590)
  t461 = extract<63:56>(v3603)
  t462 = extract<55:48>(v3603)
  t463 = extract<47:40>(v3603)
  t464 = extract<39:32>(v3603)
  t465 = extract<31:24>(v3603)
  t466 = extract<23:16>(v3603)
  t467 = extract<15:8>(v3603)
  t468 = (extract<7:0>(v3439) + zext<?>(v3459))
  t469 = zext<?>(v3657)
  t470 = extract<63:56>(v2792)
  t471 = extract<55:48>(v2792)
  t472 = extract<47:40>(v2792)
  t473 = extract<39:32>(v2792)
  t474 = extract<31:24>(v2792)
  t475 = extract<23:16>(v2792)
  t476 = extract<15:8>(v2792)
  t477 = (v3723 & 0x3fffffff)
  t478 = extract<31:0>(v3710)
  t479 = (v3736 + 0x5f)
  t480 = (v3739 & 0x3fffffff)
  t481 = -(v3728)
  t482 = extract<31:0>((v3789 + v3364))
  t483 = (v3791 & 0x3fffffff)
  t484 = (v3748 - v3728)
  t485 = (v3791 + zext<?>(v3821))
  t486 = (v3829 & 0x3fffffff)
  t487 = -(v3809)
  t488 = (v3873 - v3809)
  t489 = extract<31:0>(v3907)
  t490 = (((((((~(v3783) & ~(v3787)) == 1) ? 0x1 : 0x0) & ((v3896 == 1) ? 0x1 : 0x0)) | (((~(v3883) & ~(v3887)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3865)) + zext<?>(v3916))
  t491 = zext<?>(v3933)
  t492 = extract<31:0>(v3979)
  t493 = (v3981 + 0xdc)
  t494 = (v3990 & 0x3fffffff)
  t495 = (v4040 - v3728)
  t496 = (v3791 + zext<?>(v4050))
  t497 = (v4056 & 0x3fffffff)
  t498 = (v4081 - v3809)
  t499 = (((((((~(v3783) & ~(v3787)) == 1) ? 0x1 : 0x0) & ((v3896 == 1) ? 0x1 : 0x0)) | (((~(v3883) & ~(v3887)) == 1) ? 0x1 : 0x0)) + extract<7:0>(v3865)) + zext<?>(v4091))
  t500 = zext<?>(v4108)
  t501 = (v3723 + 0xd8)
  t502 = (v4166 & 0x3fffffff)
  t503 = (v4175 - 0xd8)
  t504 = (v3791 + extract<31:0>(v4198))
  t505 = (v4200 & 0x3fffffff)
  t506 = (((((v4192 == 1) ? 0x1 : 0x0) & ((v4230 == 1) ? 0x1 : 0x0)) + extract<7:0>(v3865)) + (((((~(v3783) & ~(v3787)) == 1) ? 0x1 : 0x0) & ((v3896 == 1) ? 0x1 : 0x0)) | (((~(v3883) & ~(v3887)) == 1) ? 0x1 : 0x0)))
  t507 = zext<?>(v4257)
  t508 = extract<31:0>(v4795)
  t509 = (v4797 & 0x3fffffff)
  t510 = (v4797 + 0x91)
  t511 = (v4812 & 0x3fffffff)
  t512 = -(v4802)
  t513 = extract<31:0>((v4866 + v4868))
  t514 = (v4870 & 0x3fffffff)
  t515 = (v4821 - 0x91)
  t516 = extract<31:0>((v4900 + v4873))
  t517 = -(v4877)
  t518 = (v4902 & 0x3fffffff)
  t519 = ((((v4894 == 1) ? 0x1 : 0x0) & ((v4967 == 1) ? 0x1 : 0x0)) + ((((((~(v4860) & ~(v4864)) == 1) ? 0x1 : 0x0) & ((v4936 == 1) ? 0x1 : 0x0)) | (((~(v4923) & ~(v4927)) == 1) ? 0x1 : 0x0)) + v3454))
  t520 = zext<?>(v4986)
  t521 = (v5051 + 0x70)
  t522 = (v5054 & 0x3fffffff)
  t523 = (v5065 - 0x70)
  t524 = (v4870 + extract<31:0>(v5088))
  t525 = (v5090 & 0x3fffffff)
  t526 = ((((v5082 == 1) ? 0x1 : 0x0) & ((v5120 == 1) ? 0x1 : 0x0)) + ((((((~(v4860) & ~(v4864)) == 1) ? 0x1 : 0x0) & ((v4936 == 1) ? 0x1 : 0x0)) | (((~(v4923) & ~(v4927)) == 1) ? 0x1 : 0x0)) + v3454))
  t527 = zext<?>(v5139)
  t528 = extract<31:0>(v5375)
  t529 = (v5377 & 0x3fffffff)
  t530 = extract<31:0>((0x8 + v5375))
  t531 = (v5390 & 0x3fffffff)
  t532 = extract<31:0>(v5407)
  t533 = (v5414 & 0x3fffffff)
  t534 = (v5393 - v5382)
  t535 = (extract<31:0>(v5407) + zext<?>(v5427))
  t536 = (v5433 & 0x3fffffff)
  t537 = (v5458 - v5417)
  t538 = (extract<7:0>(v5466) + zext<?>(v5475))
  t539 = zext<?>(v5510)
  t540 = extract<63:56>(v5607)
  t541 = extract<55:48>(v5607)
  t542 = extract<47:40>(v5607)
  t543 = extract<39:32>(v5607)
  t544 = extract<31:24>(v5607)
  t545 = extract<23:16>(v5607)
  t546 = extract<15:8>(v5607)
  t547 = extract<63:56>(v7028)
  t548 = extract<55:48>(v7028)
  t549 = extract<47:40>(v7028)
  t550 = extract<39:32>(v7028)
  t551 = extract<31:24>(v7028)
  t552 = extract<23:16>(v7028)
  t553 = extract<15:8>(v7028)
  t554 = extract<63:56>(v7059)
  t555 = extract<55:48>(v7059)
  t556 = extract<47:40>(v7059)
  t557 = extract<39:32>(v7059)
  t558 = extract<31:24>(v7059)
  t559 = extract<23:16>(v7059)
  t560 = extract<15:8>(v7059)
  t561 = extract<31:0>(v7117)
  t562 = (v7119 & 0x82d30ee)
  t563 = (v7122 + v7122)
  t564 = extract<31:0>((v7117 + v7115))
  t565 = (v7139 & 0x3fffffff)
  t566 = -(v7130)
  t567 = extract<31:0>((v7117 + v7153))
  t568 = (v7161 + 0x82d30ee)
  t569 = (v7164 & 0x3fffffff)
  t570 = (extract<31:0>(v7194) & 0x23a5d60c)
  t571 = (v7144 - 0x82d30ee)
  t572 = (v7173 - v7144)
  t573 = (extract<31:0>(v7183) + extract<31:0>(v7224))
  t574 = extract<31:0>((v7244 + v7252))
  t575 = (v7254 - v7201)
  t576 = (v7259 - extract<31:0>(v7241))
  t577 = (v7254 & 0x3fffffff)
  t578 = (v7268 & 0x3fffffff)
  t579 = (v7293 - 0x11d2eb06)
  t580 = (v7243 & 0x3fffffff)
  t581 = (v7201 | extract<31:0>(v7241))
  t582 = -(v7365)
  t583 = (v7373 & 0x3fffffff)
  t584 = (v7301 - v7293)
  t585 = (((((((v7218 == 1) ? 0x1 : 0x0) & ((v7347 == 1) ? 0x1 : 0x0)) | ((v7334 == 1) ? 0x1 : 0x0)) + extract<7:0>(v7311)) - (((((~(v7400) & ~(v7404)) == 1) ? 0x1 : 0x0) | ((((~(v7235) & ~(v7239)) == 1) ? 0x1 : 0x0) & ((v7387 == 1) ? 0x1 : 0x0))) | (extract<7:0>(v7318) & 0xc))) + 0x6)
  t586 = zext<?>(v7463)
  t587 = extract<63:56>(v7483)
  t588 = extract<55:48>(v7483)
  t589 = extract<47:40>(v7483)
  t590 = extract<39:32>(v7483)
  t591 = extract<31:24>(v7483)
  t592 = extract<23:16>(v7483)
  t593 = extract<15:8>(v7483)
  t594 = extract<63:56>(v7680)
  t595 = extract<55:48>(v7680)
  t596 = extract<47:40>(v7680)
  t597 = extract<39:32>(v7680)
  t598 = extract<31:24>(v7680)
  t599 = extract<23:16>(v7680)
  t600 = extract<15:8>(v7680)
  t601 = (extract<31:0>(v7820) & 0x1cd4aea)
  t602 = (v7855 - v7848)
  t603 = ((0xe6a575 + extract<31:0>(v7862)) + zext<?>(v7878))
  t604 = (v7855 - v7893)
  t605 = (v7884 - (v7836 + zext<?>(v7902)))
  t606 = extract<63:56>(v7501)
  t607 = extract<55:48>(v7501)
  t608 = extract<47:40>(v7501)
  t609 = extract<39:32>(v7501)
  t610 = extract<31:24>(v7501)
  t611 = extract<23:16>(v7501)
  t612 = extract<15:8>(v7501)
  t613 = extract<63:56>(v8166)
  t614 = extract<55:48>(v8166)
  t615 = extract<47:40>(v8166)
  t616 = extract<39:32>(v8166)
  t617 = extract<31:24>(v8166)
  t618 = extract<23:16>(v8166)
  t619 = extract<15:8>(v8166)
  t620 = extract<63:56>(v8280)
  t621 = extract<55:48>(v8280)
  t622 = extract<47:40>(v8280)
  t623 = extract<39:32>(v8280)
  t624 = extract<31:24>(v8280)
  t625 = extract<23:16>(v8280)
  t626 = extract<15:8>(v8280)
  t627 = (v8345 - v8336)
  t628 = (extract<31:0>(v8354) + zext<?>(v8370))
  t629 = extract<63:56>(v8389)
  t630 = extract<55:48>(v8389)
  t631 = extract<47:40>(v8389)
  t632 = extract<39:32>(v8389)
  t633 = extract<31:24>(v8389)
  t634 = extract<23:16>(v8389)
  t635 = extract<15:8>(v8389)
  t636 = extract<63:56>(v8581)
  t637 = extract<55:48>(v8581)
  t638 = extract<47:40>(v8581)
  t639 = extract<39:32>(v8581)
  t640 = extract<31:24>(v8581)
  t641 = extract<23:16>(v8581)
  t642 = extract<15:8>(v8581)
  t643 = extract<63:56>(v8615)
  t644 = extract<55:48>(v8615)
  t645 = extract<47:40>(v8615)
  t646 = extract<39:32>(v8615)
  t647 = extract<31:24>(v8615)
  t648 = extract<23:16>(v8615)
  t649 = extract<15:8>(v8615)
  t650 = extract<31:0>(v8559)
  t651 = (v8652 & 0x3fffffff)
  t652 = -(v8689)
  t653 = (extract<31:0>(v8734) + extract<31:0>(v8732))
  t654 = (0x3fffffff & v8736)
  t655 = -(v8753)
  t656 = extract<63:56>(v8813)
  t657 = extract<55:48>(v8813)
  t658 = extract<47:40>(v8813)
  t659 = extract<39:32>(v8813)
  t660 = extract<31:24>(v8813)
  t661 = extract<23:16>(v8813)
  t662 = extract<15:8>(v8813)
  t663 = extract<63:56>(v8826)
  t664 = extract<55:48>(v8826)
  t665 = extract<47:40>(v8826)
  t666 = extract<39:32>(v8826)
  t667 = extract<31:24>(v8826)
  t668 = extract<23:16>(v8826)
  t669 = extract<15:8>(v8826)
  t670 = extract<63:56>(v8839)
  t671 = extract<55:48>(v8839)
  t672 = extract<47:40>(v8839)
  t673 = extract<39:32>(v8839)
  t674 = extract<31:24>(v8839)
  t675 = extract<23:16>(v8839)
  t676 = extract<15:8>(v8839)
  t677 = extract<63:56>(v8090)
  t678 = extract<55:48>(v8090)
  t679 = extract<47:40>(v8090)
  t680 = extract<39:32>(v8090)
  t681 = extract<31:24>(v8090)
  t682 = extract<23:16>(v8090)
  t683 = extract<15:8>(v8090)
  t684 = extract<63:56>(v8863)
  t685 = extract<55:48>(v8863)
  t686 = extract<47:40>(v8863)
  t687 = extract<39:32>(v8863)
  t688 = extract<31:24>(v8863)
  t689 = extract<23:16>(v8863)
  t690 = extract<15:8>(v8863)
  t691 = extract<63:56>(v8876)
  t692 = extract<55:48>(v8876)
  t693 = extract<47:40>(v8876)
  t694 = extract<39:32>(v8876)
  t695 = extract<31:24>(v8876)
  t696 = extract<23:16>(v8876)
  t697 = extract<15:8>(v8876)
  t698 = extract<63:56>(v8477)
  t699 = extract<55:48>(v8477)
  t700 = extract<47:40>(v8477)
  t701 = extract<39:32>(v8477)
  t702 = extract<31:24>(v8477)
  t703 = extract<23:16>(v8477)
  t704 = extract<15:8>(v8477)
  t705 = extract<63:56>(v8551)
  t706 = extract<55:48>(v8551)
  t707 = extract<47:40>(v8551)
  t708 = extract<39:32>(v8551)
  t709 = extract<31:24>(v8551)
  t710 = extract<23:16>(v8551)
  t711 = extract<15:8>(v8551)
  t712 = extract<63:56>(v8655)
  t713 = extract<55:48>(v8655)
  t714 = extract<47:40>(v8655)
  t715 = extract<39:32>(v8655)
  t716 = extract<31:24>(v8655)
  t717 = extract<23:16>(v8655)
  t718 = extract<15:8>(v8655)
  t719 = (v8736 & 0x3fffffff)
  t720 = ((((((~(v8726) & ~(v8730)) == 1) ? 0x1 : 0x0) & ((v8931 == 1) ? 0x1 : 0x0)) | (((~(v8792) & ~(v8796)) == 1) ? 0x1 : 0x0)) + v3454)
  t721 = zext<?>(v8966)
  t722 = extract<63:56>(v9090)
  t723 = extract<55:48>(v9090)
  t724 = extract<47:40>(v9090)
  t725 = extract<39:32>(v9090)
  t726 = extract<31:24>(v9090)
  t727 = extract<23:16>(v9090)
  t728 = extract<15:8>(v9090)
  t729 = extract<63:56>(v9275)
  t730 = extract<55:48>(v9275)
  t731 = extract<47:40>(v9275)
  t732 = extract<39:32>(v9275)
  t733 = extract<31:24>(v9275)
  t734 = extract<23:16>(v9275)
  t735 = extract<15:8>(v9275)
  t736 = extract<63:56>(v9685)
  t737 = extract<55:48>(v9685)
  t738 = extract<47:40>(v9685)
  t739 = extract<39:32>(v9685)
  t740 = extract<31:24>(v9685)
  t741 = extract<23:16>(v9685)
  t742 = extract<15:8>(v9685)
  t743 = extract<63:56>(v9689)
  t744 = extract<55:48>(v9689)
  t745 = extract<47:40>(v9689)
  t746 = extract<39:32>(v9689)
  t747 = extract<31:24>(v9689)
  t748 = extract<23:16>(v9689)
  t749 = extract<15:8>(v9689)
  t750 = extract<63:56>(v9709)
  t751 = extract<55:48>(v9709)
  t752 = extract<47:40>(v9709)
  t753 = extract<39:32>(v9709)
  t754 = extract<31:24>(v9709)
  t755 = extract<23:16>(v9709)
  t756 = extract<15:8>(v9709)
  t757 = extract<63:56>(v9705)
  t758 = extract<55:48>(v9705)
  t759 = extract<47:40>(v9705)
  t760 = extract<39:32>(v9705)
  t761 = extract<31:24>(v9705)
  t762 = extract<23:16>(v9705)
  t763 = extract<15:8>(v9705)
  t764 = extract<63:56>(v9663)
  t765 = extract<55:48>(v9663)
  t766 = extract<47:40>(v9663)
  t767 = extract<39:32>(v9663)
  t768 = extract<31:24>(v9663)
  t769 = extract<23:16>(v9663)
  t770 = extract<15:8>(v9663)
  t771 = extract<63:56>(v9719)
  t772 = extract<55:48>(v9719)
  t773 = extract<47:40>(v9719)
  t774 = extract<39:32>(v9719)
  t775 = extract<31:24>(v9719)
  t776 = extract<23:16>(v9719)
  t777 = extract<15:8>(v9719)
  t778 = extract<63:56>(v9697)
  t779 = extract<55:48>(v9697)
  t780 = extract<47:40>(v9697)
  t781 = extract<39:32>(v9697)
  t782 = extract<31:24>(v9697)
  t783 = extract<23:16>(v9697)
  t784 = extract<15:8>(v9697)
  t785 = extract<63:56>(v9847)
  t786 = extract<55:48>(v9847)
  t787 = extract<47:40>(v9847)
  t788 = extract<39:32>(v9847)
  t789 = extract<31:24>(v9847)
  t790 = extract<23:16>(v9847)
  t791 = extract<15:8>(v9847)
  t792 = extract<63:56>(v9968)
  t793 = extract<55:48>(v9968)
  t794 = extract<47:40>(v9968)
  t795 = extract<39:32>(v9968)
  t796 = extract<31:24>(v9968)
  t797 = extract<23:16>(v9968)
  t798 = extract<15:8>(v9968)
  t799 = extract<63:56>(v10019)
  t800 = extract<55:48>(v10019)
  t801 = extract<47:40>(v10019)
  t802 = extract<39:32>(v10019)
  t803 = extract<31:24>(v10019)
  t804 = extract<23:16>(v10019)
  t805 = extract<15:8>(v10019)
  t806 = extract<7:0>(v10036)
  t807 = (0x2 * extract<7:0>(v10036))
  t808 = (0x3 * extract<7:0>(v10036))
  t809 = (0x4 * extract<7:0>(v10036))
  t810 = (0x5 * extract<7:0>(v10036))
  t811 = (0x6 * extract<7:0>(v10036))
  t812 = (0x7 * extract<7:0>(v10036))
  t813 = (0x8 * extract<7:0>(v10036))
  t814 = (0x9 * extract<7:0>(v10036))
  t815 = (0xa * extract<7:0>(v10036))
  t816 = (0xb * extract<7:0>(v10036))
  t817 = (0xc * extract<7:0>(v10036))
  t818 = (0xd * extract<7:0>(v10036))
  t819 = (0xe * extract<7:0>(v10036))
  t820 = (0xf * extract<7:0>(v10036))
  t821 = (0x10 * extract<7:0>(v10036))
  t822 = (0x11 * extract<7:0>(v10036))
  t823 = (0x12 * extract<7:0>(v10036))
  t824 = (0x13 * extract<7:0>(v10036))
  t825 = (0x14 * extract<7:0>(v10036))
  t826 = (0x15 * extract<7:0>(v10036))
  t827 = (0x16 * extract<7:0>(v10036))
  t828 = (0x17 * extract<7:0>(v10036))
  t829 = (0x18 * extract<7:0>(v10036))
  t830 = (0x19 * extract<7:0>(v10036))
  t831 = (0x1a * extract<7:0>(v10036))
  t832 = (0x1b * extract<7:0>(v10036))
  t833 = (0x1c * extract<7:0>(v10036))
  t834 = (0x1d * extract<7:0>(v10036))
  t835 = (0x1e * extract<7:0>(v10036))
  t836 = (0x1f * extract<7:0>(v10036))
  t837 = (0x20 * extract<7:0>(v10036))
  t838 = (0x21 * extract<7:0>(v10036))
  t839 = (0x22 * extract<7:0>(v10036))
  t840 = (0x23 * extract<7:0>(v10036))
  t841 = (0x24 * extract<7:0>(v10036))
  t842 = (0x25 * extract<7:0>(v10036))
  t843 = (0x26 * extract<7:0>(v10036))
  t844 = (0x27 * extract<7:0>(v10036))
  t845 = (0x28 * extract<7:0>(v10036))
  t846 = (0x29 * extract<7:0>(v10036))
```

## Pseudocode (live statements, instruction-grouped)

```c

    // 0x18039025e: pop rbx
    rbx = v2056;

    // 0x18039025f: pop rax
    rax = v2123;

    // 0x1803901b4: pop rax
    rax = v2250;

    // 0x1800f4382: mov rax, qword ptr [r12]
    rax = v2677;

    // 0x1808ddefe: mov rbp, rsp
    rbp = v2770;

    // 0x1808ddf08: mov r14, qword ptr [r12 + 0x138]
    r14 = v2053;

    // 0x1808ddf10: mov rax, qword ptr [r12 + 0x170]
    rax = v2411;

    // 0x1808ddf1f: mov r9, qword ptr [r12 + 0x178]
    r9 = v2057;

    // 0x1808ddf2e: mov r11, qword ptr [r12 + 0x198]
    r11 = v2731;

    // 0x1808ddf4f: mov rdi, rcx
    rdi = v2831;

    // 0x1808ddf52: mov r10, rcx
    r10 = v2831;

    // 0x1808ddf55: xor rdi, rax
    rdi = v2833;

    // 0x1808ddf5c: mov rcx, rdi
    rcx = v2846;

    // 0x1808ddf63: mov rsi, rdi
    rsi = v2846;

    // 0x1808ddf7a: mov r8, r10
    r8 = v2837;

    // 0x1808ddf7d: xor r8, rdi
    r8 = v2882;

    // 0x1808ddf84: mov rcx, r8
    rcx = v2893;

    // 0x1808ddf8b: mov rbx, r8
    rbx = v2893;

    // 0x1808ddf92: shr rbx, cl
    rbx = v2908;

    // 0x1808ddfba: mov r8, r10
    r8 = v2837;

    // 0x1808ddfc1: mov rsi, r10
    rsi = v2837;

    // 0x1808ddfc4: xor rsi, rax
    rsi = v2953;

    // 0x1808ddfcb: mov rcx, rsi
    rcx = v2977;

    // 0x1808ddfd2: mov r10, rsi
    r10 = v2977;

    // 0x1808ddfd9: lea r15, [r9 + r14]
    r15 = t1;

    // 0x1808ddff1: mov r9, rbx
    r9 = v2933;

    // 0x1808de005: sub rsi, r15
    rsi = t2;

    // 0x1808de008: mov r13, rsi
    r13 = v3050;

    // 0x1808de01e: or rax, rdi
    rax = v2946;

    // 0x1808de035: mov rdi, r8
    rdi = v2955;

    // 0x1808de038: xor rdi, rax
    rdi = v3108;

    // 0x1808de03f: mov rcx, rdi
    rcx = v3119;

    // 0x1808de046: mov r10, rdi
    r10 = v3119;

    // 0x1808de079: lea rax, [rsi + r13]
    rax = t3;

    // 0x1808de07d: imul rax, rcx
    rax = v3208;

    // 0x1808de0b0: mov rcx, r10
    rcx = v3258;

    // 0x1808de0b7: sub rcx, r15
    rcx = t4;

    // 0x1808de0ba: add rcx, rsi
    rcx = t5;

    // 0x1808de0bd: sub rcx, rax
    rcx = t6;

    // 0x1808de0c0: add rdx, r15
    rdx = t7;

    // 0x1808de0c3: add rdx, rax
    rdx = t8;

    // 0x1808de0ca: mov r8, rdi
    r8 = v3256;

    // 0x1808de0d4: add rdx, rcx
    rdx = v3305;

    // 0x1808de0dc: mov eax, r14d
    rax = t9;

    // 0x1808de0df: and eax, ebx
    rax = t10;

    // 0x1808de0e1: lea ecx, [r14 + 0x3c]
    rcx = t11;

    // 0x1808de0e5: and ecx, ebx
    rcx = t12;

    // 0x1808de0e7: mov r11, r14
    r11 = v2792;

    // 0x1808de0ea: shr r11, 0x1e
    r11 = t13;

    // 0x1808de0ee: mov esi, r11d
    rsi = t14;

    // 0x1808de0f1: and esi, ebx
    rsi = t15;

    // 0x1808de0f5: mov eax, r11d
    rax = t16;

    // 0x1808de0ff: adc eax, 0
    rax = t17;

    // 0x1808de102: mov edi, eax
    rdi = t17;

    // 0x1808de104: shl rax, 0x1e
    rax = t18;

    // 0x1808de108: or rcx, rax
    rcx = t19;

    // 0x1808de10b: and edi, ebx
    rdi = t20;

    // 0x1808de10d: mov rax, r14
    rax = v2792;

    // 0x1808de110: shr rax, 0x3c
    rax = t21;

    // 0x1808de11d: adc al, 0
    rax = t22;

    // 0x1808de11f: mov rsi, qword ptr [r12]
    rsi = v2710;

    // 0x1808de12a: mov rsi, qword ptr [r12 + 8]
    rsi = v2059;

    // 0x1808de133: mov rsi, qword ptr [r12 + 0x38]
    rsi = v2050;

    // 0x1808de13c: mov rsi, qword ptr [r12 + 0x50]
    rsi = v2234;

    // 0x1808de148: mov rsi, qword ptr [r12 + 0x78]
    rsi = v2048;

    // 0x1808de151: mov rsi, qword ptr [r12 + 0x80]
    rsi = v2049;

    // 0x1808de160: mov rsi, qword ptr [r12 + 0xa0]
    rsi = v2055;

    // 0x1808de16c: mov rsi, qword ptr [r12 + 0xb8]
    rsi = v2054;

    // 0x1808de178: mov rsi, qword ptr [r12 + 0xc0]
    rsi = v2398;

    // 0x1808de187: mov rsi, qword ptr [r12 + 0xf0]
    rsi = v2247;

    // 0x1808de196: mov rsi, qword ptr [r12 + 0x120]
    rsi = v2058;

    // 0x1808de1d8: movzx eax, al
    rax = t23;

    // 0x1808de1db: shl rax, 0x3c
    rax = t24;

    // 0x1808de1e9: and rcx, rdx
    rcx = t25;

    // 0x1808de1ec: sub rcx, r10
    rcx = t26;

    // 0x1808de1ef: add rcx, rax
    rcx = t27;

    // 0x1808de204: mov rcx, r14
    rcx = v2792;

    // 0x1808de20e: lea r9d, [r15 + r14]
    r9 = t28;

    // 0x1808de212: mov r14d, r9d
    r14 = t28;

    // 0x1808de215: and r14d, eax
    r14 = t29;

    // 0x1808de218: lea r13d, [r15 + rcx]
    r13 = t30;

    // 0x1808de21c: add r13d, 0x5f
    r13 = t31;

    // 0x1808de220: and r13d, eax
    r13 = t32;

    // 0x1808de235: seta r8b
    r8 = t33;

    // 0x1808de239: lea ebx, [r8 + r11]
    rbx = t34;

    // 0x1808de23d: lea esi, [rbx + r10]
    rsi = t34;

    // 0x1808de248: mov r12d, esi
    r12 = t34;

    // 0x1808de24b: and r12d, eax
    r12 = t35;

    // 0x1808de257: mov edi, ebx
    rdi = t34;

    // 0x1808de259: adc edi, r10d
    rdi = t36;

    // 0x1808de25c: mov ecx, edi
    rcx = t36;

    // 0x1808de25e: shl rdi, 0x1e
    rdi = t37;

    // 0x1808de262: or r13, rdi
    r13 = t38;

    // 0x1808de26b: mov rdi, qword ptr [rbp - 0xb8]
    rdi = v3439;

    // 0x1808de272: sub dil, al
    rdi = v3863;

    // 0x1808de275: and ecx, r11d
    rcx = t39;

    // 0x1808de27b: seta al
    rax = t40;

    // 0x1808de284: sete dl
    rdx = t41;

    // 0x1808de287: and r8b, dl
    r8 = t42;

    // 0x1808de28a: or r8b, al
    r8 = t43;

    // 0x1808de290: mov eax, r8d
    rax = t44;

    // 0x1808de293: adc al, dil
    rax = t45;

    // 0x1808de296: movzx eax, al
    rax = t46;

    // 0x1808de299: shl rax, 0x3c
    rax = t47;

    // 0x1808de2a7: and r13, rcx
    r13 = t48;

    // 0x1808de2b1: sub r13, rcx
    r13 = t49;

    // 0x1808de2b4: add r13, rax
    r13 = t50;

    // 0x1808de2b7: mov r11, qword ptr [rbp - 0x98]
    r11 = v3256;

    // 0x1808de2c2: mov al, byte ptr [r13 + rcx]
    rax = t51;

    // 0x1808de2c7: mov rcx, qword ptr [rbp - 0xb0]
    rcx = v2792;

    // 0x1808de2ce: add r15d, ecx
    r15 = t52;

    // 0x1808de2d1: add r15d, 0xdc
    r15 = t53;

    // 0x1808de2e9: shr al, 6
    rax = t51;

    // 0x1808de2fe: and r15d, edx
    r15 = t54;

    // 0x1808de304: adc r10d, ebx
    r10 = t55;

    // 0x1808de307: mov ecx, r10d
    rcx = t55;

    // 0x1808de30a: shl r10, 0x1e
    r10 = t56;

    // 0x1808de30e: or r15, r10
    r15 = t57;

    // 0x1808de311: and ecx, edx
    rcx = t58;

    // 0x1808de316: mov ecx, r8d
    rcx = t59;

    // 0x1808de319: adc cl, dil
    rcx = t60;

    // 0x1808de31c: movzx ecx, cl
    rcx = t61;

    // 0x1808de31f: shl rcx, 0x3c
    rcx = t62;

    // 0x1808de32d: and r15, r10
    r15 = t63;

    // 0x1808de337: sub r15, rbx
    r15 = t64;

    // 0x1808de33a: add r15, rcx
    r15 = t65;

    // 0x1808de341: add r15, r13
    r15 = v4003;

    // 0x1808de348: mov r13, r11
    r13 = v3971;

    // 0x1808de350: add r9d, eax
    r9 = t66;

    // 0x1808de353: and r9d, edx
    r9 = t67;

    // 0x1808de35b: setb cl
    rcx = t68;

    // 0x1808de35e: add esi, ecx
    rsi = t69;

    // 0x1808de360: mov rax, rsi
    rax = v4201;

    // 0x1808de363: shl rax, 0x1e
    rax = t70;

    // 0x1808de367: or r9, rax
    r9 = t71;

    // 0x1808de370: sete al
    rax = t72;

    // 0x1808de373: and cl, al
    rcx = t73;

    // 0x1808de375: add cl, dil
    rcx = t74;

    // 0x1808de378: add cl, r8b
    rcx = t75;

    // 0x1808de37b: movzx eax, cl
    rax = t76;

    // 0x1808de37e: shl rax, 0x3c
    rax = t77;

    // 0x1808de382: and r9, r10
    r9 = t78;

    // 0x1808de385: or r9, rax
    r9 = t79;

    // 0x1808de3a9: mov rdi, rbx
    rdi = v4128;

    // 0x1808de3ac: sub rdi, r9
    rdi = t80;

    // 0x1808de3af: sub r9, rsi
    r9 = t81;

    // 0x1808de3b2: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4018;

    // 0x1808de3f0: mov rdx, r10
    rdx = v4284;

    // 0x1808de3f3: xor rdx, rax
    rdx = v4432;

    // 0x1808de3fa: mov rcx, rdx
    rcx = v4443;

    // 0x1808de401: mov r15, rdx
    r15 = v4443;

    // 0x1808de41f: mov rdx, r10
    rdx = v4284;

    // 0x1808de422: xor rdx, rax
    rdx = v4490;

    // 0x1808de429: mov rcx, rdx
    rcx = v4501;

    // 0x1808de430: mov r8, rdx
    r8 = v4501;

    // 0x1808de45b: mov rdx, r10
    rdx = v4284;

    // 0x1808de45e: xor rdx, rax
    rdx = v4557;

    // 0x1808de465: mov rcx, rdx
    rcx = v4568;

    // 0x1808de46c: mov r8, rdx
    r8 = v4568;

    // 0x1808de497: xor r10, rdx
    r10 = v4624;

    // 0x1808de49e: mov rcx, r10
    rcx = v4633;

    // 0x1808de4a5: mov r8, r10
    r8 = v4633;

    // 0x1808de4f1: imul rdi, rcx
    rdi = v4324;

    // 0x1808de4f5: add rdi, r9
    rdi = t82;

    // 0x1808de50f: mov r11, qword ptr [rbp - 0xb0]
    r11 = v2792;

    // 0x1808de516: lea edi, [rsi + r11]
    rdi = t83;

    // 0x1808de51a: mov r8d, edi
    r8 = t83;

    // 0x1808de51d: and r8d, ebx
    r8 = t84;

    // 0x1808de526: add edi, r9d
    rdi = t85;

    // 0x1808de529: and edi, ebx
    rdi = t86;

    // 0x1808de542: seta dl
    rdx = t87;

    // 0x1808de545: mov rax, qword ptr [rbp - 0x108]
    rax = v3364;

    // 0x1808de54c: lea r8d, [rdx + rax]
    r8 = t88;

    // 0x1808de550: lea r10d, [r8 + rbx]
    r10 = t88;

    // 0x1808de554: mov r14d, r10d
    r14 = t88;

    // 0x1808de557: and r14d, r15d
    r14 = t89;

    // 0x1808de55f: setb al
    rax = t90;

    // 0x1808de562: lea r9d, [rax + r10]
    r9 = t91;

    // 0x1808de566: mov r15, r9
    r15 = v4903;

    // 0x1808de569: shl r15, 0x1e
    r15 = t92;

    // 0x1808de56d: or rdi, r15
    rdi = t93;

    // 0x1808de573: seta bl
    rbx = t94;

    // 0x1808de57d: sete r8b
    r8 = t95;

    // 0x1808de581: and dl, r8b
    rdx = t96;

    // 0x1808de584: or dl, bl
    rdx = t97;

    // 0x1808de586: add dl, byte ptr [rbp - 0xb8]
    rdx = t98;

    // 0x1808de593: sete bl
    rbx = t99;

    // 0x1808de596: and al, bl
    rax = t100;

    // 0x1808de598: add al, dl
    rax = t101;

    // 0x1808de59a: movzx eax, al
    rax = t102;

    // 0x1808de59d: shl rax, 0x3c
    rax = t103;

    // 0x1808de5ab: and rdi, r8
    rdi = t104;

    // 0x1808de5ae: or rdi, rax
    rdi = t105;

    // 0x1808de5b8: mov rbx, r9
    rbx = v5013;

    // 0x1808de5bb: sub rbx, rdi
    rbx = t106;

    // 0x1808de5be: imul rbx, rcx
    rbx = v5017;

    // 0x1808de5c9: sub rdi, r15
    rdi = t107;

    // 0x1808de5cc: add rbx, rdi
    rbx = t108;

    // 0x1808de5d3: lea ecx, [rsi + r11]
    rcx = t109;

    // 0x1808de5d7: add ecx, 0x70
    rcx = t110;

    // 0x1808de5df: and ecx, eax
    rcx = t111;

    // 0x1808de5e6: setb al
    rax = t112;

    // 0x1808de5e9: add r10d, eax
    r10 = t113;

    // 0x1808de5ec: mov rdi, r10
    rdi = v5091;

    // 0x1808de5ef: shl rdi, 0x1e
    rdi = t114;

    // 0x1808de5f3: or rcx, rdi
    rcx = t115;

    // 0x1808de5fd: sete dil
    rdi = t116;

    // 0x1808de601: and al, dil
    rax = t117;

    // 0x1808de604: add al, dl
    rax = t118;

    // 0x1808de606: movzx eax, al
    rax = t119;

    // 0x1808de609: shl rax, 0x3c
    rax = t120;

    // 0x1808de60d: and rcx, r8
    rcx = t121;

    // 0x1808de610: or rcx, rax
    rcx = t122;

    // 0x1808de613: mov rsi, r9
    rsi = v5013;

    // 0x1808de616: mov r14, r9
    r14 = v5013;

    // 0x1808de619: sub r14, rcx
    r14 = t123;

    // 0x1808de61c: mov r11, r15
    r11 = v5029;

    // 0x1808de61f: sub rcx, r15
    rcx = t124;

    // 0x1808de64a: imul r14, r10
    r14 = v5168;

    // 0x1808de64e: add r14, rcx
    r14 = t125;

    // 0x1808de65b: mov r9, qword ptr [rbp - 0x30]
    r9 = v2820;

    // 0x1808de662: mov rcx, qword ptr [rbp - 0x90]
    rcx = v3577;

    // 0x1808de66c: mov rdx, rsi
    rdx = v5266;

    // 0x1808de67f: mov rdx, rcx
    rdx = v5264;

    // 0x1808de695: imul r8, r10
    r8 = v5286;

    // 0x1808de6be: mov rdx, qword ptr [rbp - 0x38]
    rdx = v3050;

    // 0x1808de6c2: add rdx, rbx
    rdx = t126;

    // 0x1808de6c5: imul rdx, qword ptr [rbp - 0x50]
    rdx = v5363;

    // 0x1808de6ca: mov r9, qword ptr [rbp - 0x28]
    r9 = v3564;

    // 0x1808de6ce: mov eax, r9d
    rax = t127;

    // 0x1808de6d6: and eax, ecx
    rax = t128;

    // 0x1808de6d8: lea r12d, [r9 + 8]
    r12 = t129;

    // 0x1808de6dc: and r12d, ecx
    r12 = t130;

    // 0x1808de6e5: mov r8, r9
    r8 = v5375;

    // 0x1808de6e8: mov rcx, r9
    rcx = v5375;

    // 0x1808de6eb: shr r8, 0x1e
    r8 = t131;

    // 0x1808de6ef: mov r9d, r8d
    r9 = t132;

    // 0x1808de6f2: and r9d, r13d
    r9 = t133;

    // 0x1808de6f8: adc r8d, 0
    r8 = t134;

    // 0x1808de6fc: mov eax, r8d
    rax = t134;

    // 0x1808de6ff: shl r8, 0x1e
    r8 = t135;

    // 0x1808de703: or r12, r8
    r12 = t136;

    // 0x1808de706: and eax, r13d
    rax = t137;

    // 0x1808de709: shr rcx, 0x3c
    rcx = t138;

    // 0x1808de71c: adc cl, 0
    rcx = t139;

    // 0x1808de71f: movzx eax, cl
    rax = t140;

    // 0x1808de722: shl rax, 0x3c
    rax = t141;

    // 0x1808de730: and r12, rcx
    r12 = t142;

    // 0x1808de733: or r12, rax
    r12 = t143;

    // 0x1808de73d: sub rax, r12
    rax = t144;

    // 0x1808de740: imul rax, r10
    rax = v5539;

    // 0x1808de744: mov rcx, qword ptr [rbp - 0x20]
    rcx = v2999;

    // 0x1808de748: sub rbx, rcx
    rbx = t145;

    // 0x1808de74b: add rbx, r12
    rbx = t146;

    // 0x1808de74e: sub rbx, rdx
    rbx = t147;

    // 0x1808de751: add rbx, rax
    rbx = t148;

    // 0x1808de754: add rdi, rcx
    rdi = t149;

    // 0x1808de757: add rdi, rdx
    rdi = t150;

    // 0x1808de75a: mov r12, qword ptr [rbp - 0x98]
    r12 = v3256;

    // 0x1808de765: add rdi, rbx
    rdi = v5593;

    // 0x1808de779: mov r15, qword ptr [rbp - 0x30]
    r15 = v2820;

    // 0x1808de791: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3190;

    // 0x1808de795: imul r8, rdi
    r8 = v5647;

    // 0x1808de799: mov r10, qword ptr [rbp - 0x90]
    r10 = v3577;

    // 0x1808de7b3: add rcx, rax
    rcx = v5689;

    // 0x1808de7dd: imul rsi, rdi
    rsi = v5739;

    // 0x1808de7ea: mov rdx, rax
    rdx = v5775;

    // 0x1808de7f7: mov r9, qword ptr [rbp - 0x40]
    r9 = v2837;

    // 0x1808de7fb: xor r9, rax
    r9 = v5785;

    // 0x1808de802: mov rcx, r9
    rcx = v5796;

    // 0x1808de809: mov r10, r9
    r10 = v5796;

    // 0x1808de817: add rdx, r8
    rdx = v5783;

    // 0x1808de843: mov r14, qword ptr [rbp - 0xf0]
    r14 = v3644;

    // 0x1808de84a: mov r10, r14
    r10 = v5878;

    // 0x1808de84d: xor r10, r9
    r10 = v5876;

    // 0x1808de854: mov rcx, r10
    rcx = v5889;

    // 0x1808de85b: mov rax, r10
    rax = v5889;

    // 0x1808de872: mov rbx, r14
    rbx = v5878;

    // 0x1808de875: xor rbx, r11
    rbx = v5925;

    // 0x1808de87c: mov rcx, rbx
    rcx = v5936;

    // 0x1808de883: mov r10, rbx
    r10 = v5936;

    // 0x1808de8a5: mov r11, r14
    r11 = v5878;

    // 0x1808de8a8: xor r11, r9
    r11 = v5987;

    // 0x1808de8af: mov rcx, r11
    rcx = v5998;

    // 0x1808de8b6: mov rbx, r11
    rbx = v5998;

    // 0x1808de8e4: imul r8, rdi
    r8 = v5868;

    // 0x1808de8fa: mov r10, r14
    r10 = v5878;

    // 0x1808de8fd: xor r10, r9
    r10 = v6083;

    // 0x1808de904: mov rcx, r10
    rcx = v6094;

    // 0x1808de90b: mov r11, r10
    r11 = v6094;

    // 0x1808de936: mov rdx, rcx
    rdx = v6155;

    // 0x1808de947: mov r10, r14
    r10 = v5878;

    // 0x1808de94a: xor r10, r9
    r10 = v6175;

    // 0x1808de951: mov rcx, r10
    rcx = v6186;

    // 0x1808de958: mov r11, r10
    r11 = v6186;

    // 0x1808de980: add rax, r8
    rax = v6063;

    // 0x1808de98d: mov r13, qword ptr [rbp - 0xf8]
    r13 = v4782;

    // 0x1808de994: mov r9, r13
    r9 = v6265;

    // 0x1808de997: xor r9, r8
    r9 = v6263;

    // 0x1808de99e: mov rcx, r9
    rcx = v6276;

    // 0x1808de9a5: mov r10, r9
    r10 = v6276;

    // 0x1808de9bc: mov rbx, r13
    rbx = v6265;

    // 0x1808de9bf: mov r14, r13
    r14 = v6265;

    // 0x1808de9c2: xor rbx, r11
    rbx = v6312;

    // 0x1808de9c9: mov rcx, rbx
    rcx = v6325;

    // 0x1808de9d0: mov r9, rbx
    r9 = v6325;

    // 0x1808de9e5: mov rcx, qword ptr [rbp - 0xa0]
    rcx = v4018;

    // 0x1808de9ec: mov r8, r12
    r8 = v5601;

    // 0x1808de9ff: mov rdx, r12
    rdx = v5601;

    // 0x1808dea0c: mov rcx, rsi
    rcx = v6402;

    // 0x1808dea0f: or rcx, rdi
    rcx = v6382;

    // 0x1808dea20: mov r13, r8
    r13 = v6435;

    // 0x1808dea2a: mov rcx, qword ptr [rbp - 0x48]
    rcx = v5186;

    // 0x1808dea34: lea r15, [rax + r13]
    r15 = v6255;

    // 0x1808dea65: mov rsi, rcx
    rsi = v6521;

    // 0x1808dea79: mov rbx, r14
    rbx = v6316;

    // 0x1808dea7c: mov r12, r14
    r12 = v6316;

    // 0x1808dea7f: xor rbx, r9
    rbx = v6536;

    // 0x1808dea86: mov rcx, rbx
    rcx = v6549;

    // 0x1808dea8d: mov r14, rbx
    r14 = v6549;

    // 0x1808deacc: mov rbx, r12
    rbx = v6540;

    // 0x1808deacf: xor rbx, r9
    rbx = v6634;

    // 0x1808dead6: mov rcx, rbx
    rcx = v6645;

    // 0x1808deadd: mov r14, rbx
    r14 = v6645;

    // 0x1808deb23: mov r14, r12
    r14 = v6540;

    // 0x1808deb26: xor r14, r9
    r14 = v6746;

    // 0x1808deb2d: mov rcx, r14
    rcx = v6757;

    // 0x1808deb34: mov r12, r14
    r12 = v6757;

    // 0x1808deb4b: sub r12, r13
    r12 = v6804;

    // 0x1808deb4e: sub r12, r11
    r12 = v6812;

    // 0x1808deb5e: add r11, r15
    r11 = v6471;

    // 0x1808deb6a: mov rsi, rcx
    rsi = v6848;

    // 0x1808deb74: add r11, rax
    r11 = v6838;

    // 0x1808deb98: mov rcx, qword ptr [rbp - 0x100]
    rcx = v6402;

    // 0x1808deba9: add rax, r8
    rax = v6898;

    // 0x1808debc3: or rcx, rsi
    rcx = v6859;

    // 0x1808debca: or rax, rcx
    rax = v6980;

    // 0x1808debd7: imul rcx, rax
    rcx = v7012;

    // 0x1808debe8: imul rdx, qword ptr [rbp - 0x68]
    rdx = v3486;

    // 0x1808debfb: imul rcx, rax
    rcx = v7043;

    // 0x1808dec0c: imul rax, qword ptr [rbp - 0x70]
    rax = v3499;

    // 0x1808dec15: mov r10, qword ptr [rbp - 0x78]
    r10 = v3525;

    // 0x1808dec19: sub r10, qword ptr [rbp - 0x28]
    r10 = t151;

    // 0x1808dec20: mov rax, qword ptr [rbp - 0x80]
    rax = v3168;

    // 0x1808dec24: or rax, qword ptr [rbp - 0x88]
    rax = v3088;

    // 0x1808dec2f: or r12, qword ptr [rbp - 0x20]
    r12 = v6155;

    // 0x1808dec33: mov r14, r12
    r14 = v7102;

    // 0x1808dec3f: mov rdi, qword ptr [rbp - 0xa8]
    rdi = v3603;

    // 0x1808dec46: mov ecx, edi
    rcx = t152;

    // 0x1808dec48: and ecx, eax
    rcx = t153;

    // 0x1808dec4a: add ecx, ecx
    rcx = t154;

    // 0x1808dec4c: lea ebx, [rdi + rax]
    rbx = t155;

    // 0x1808dec54: and ebx, edx
    rbx = t156;

    // 0x1808dec56: neg ecx
    rcx = t157;

    // 0x1808dec58: lea r13d, [rdi + rcx]
    r13 = t158;

    // 0x1808dec5c: add r13d, 0x82d30ee
    r13 = t159;

    // 0x1808dec63: and r13d, edx
    r13 = t160;

    // 0x1808dec66: mov r8, rdi
    r8 = v7117;

    // 0x1808dec69: shr r8, 0x1e
    r8 = t161;

    // 0x1808dec6d: mov rsi, rdi
    rsi = v7117;

    // 0x1808dec70: mov r15, rdi
    r15 = v7117;

    // 0x1808dec73: shr rsi, 0x1d
    rsi = t162;

    // 0x1808dec77: and esi, 0x23a5d60c
    rsi = t163;

    // 0x1808dec81: setb cl
    rcx = t164;

    // 0x1808dec89: seta dil
    rdi = t165;

    // 0x1808dec8d: add r8d, ecx
    r8 = t166;

    // 0x1808dec96: lea eax, [r8 + r9]
    rax = t167;

    // 0x1808dec9a: mov ebx, eax
    rbx = t167;

    // 0x1808dec9c: sub eax, esi
    rax = t168;

    // 0x1808dec9e: sub eax, edi
    rax = t169;

    // 0x1808deca0: mov r11d, eax
    r11 = t169;

    // 0x1808deca3: shl rax, 0x1e
    rax = t170;

    // 0x1808deca7: or r13, rax
    r13 = t171;

    // 0x1808decaa: and ebx, edx
    rbx = t172;

    // 0x1808decac: and r11d, edx
    r11 = t173;

    // 0x1808decaf: mov rax, r15
    rax = v7192;

    // 0x1808decb2: shr r15, 0x3c
    r15 = t174;

    // 0x1808decb6: shr rax, 0x3b
    rax = t175;

    // 0x1808decba: and al, 0xc
    rax = t176;

    // 0x1808decbf: setb r9b
    r9 = t177;

    // 0x1808decca: sete r8b
    r8 = t178;

    // 0x1808decce: and cl, r8b
    rcx = t179;

    // 0x1808decd1: or cl, r9b
    rcx = t180;

    // 0x1808decd4: or esi, edi
    rsi = t181;

    // 0x1808decd6: neg esi
    rsi = t182;

    // 0x1808decde: sete sil
    rsi = t183;

    // 0x1808dece2: and dil, sil
    rdi = t184;

    // 0x1808decf2: mov rdx, qword ptr [rbp - 0x148]
    rdx = v5607;

    // 0x1808ded04: seta dl
    rdx = t185;

    // 0x1808ded07: or dl, dil
    rdx = t186;

    // 0x1808ded0a: or dl, al
    rdx = t187;

    // 0x1808ded0c: add cl, r15b
    rcx = t188;

    // 0x1808ded0f: sub cl, dl
    rcx = t189;

    // 0x1808ded11: add cl, 6
    rcx = t190;

    // 0x1808ded14: movzx eax, cl
    rax = t191;

    // 0x1808ded17: shl rax, 0x3c
    rax = t192;

    // 0x1808ded25: and r13, rcx
    r13 = t193;

    // 0x1808ded28: or r13, rax
    r13 = t194;

    // 0x1808ded2f: mov r15, qword ptr [rbp - 0x28]
    r15 = v3564;

    // 0x1808ded33: lea rdx, [r14 + r15]
    rdx = v7501;

    // 0x1808ded37: mov rcx, r13
    rcx = v7483;

    // 0x1808ded3a: sub rcx, rdx
    rcx = t195;

    // 0x1808ded3d: mov rax, rcx
    rax = v7507;

    // 0x1808ded40: mov r9, rcx
    r9 = v7507;

    // 0x1808ded52: mov rbx, qword ptr [rbp - 0x30]
    rbx = v2820;

    // 0x1808ded59: sub rcx, rdx
    rcx = t196;

    // 0x1808ded5c: sub rcx, rax
    rcx = v7534;

    // 0x1808ded69: add rsi, rcx
    rsi = t197;

    // 0x1808ded6c: mov r11, qword ptr [rbp - 0x48]
    r11 = v6453;

    // 0x1808ded78: add rax, r14
    rax = v7111;

    // 0x1808ded7b: mov rdi, r10
    rdi = v7076;

    // 0x1808ded7e: sub rdi, rax
    rdi = v7576;

    // 0x1808ded81: sub rdi, rsi
    rdi = v7578;

    // 0x1808ded84: add rdx, rcx
    rdx = v7503;

    // 0x1808ded87: sub r9, rcx
    r9 = v7517;

    // 0x1808ded8a: mov r13, qword ptr [rbp - 0xe8]
    r13 = v6848;

    // 0x1808ded95: add rdx, rdi
    rdx = v7594;

    // 0x1808ded98: sub r9, rdi
    r9 = v7602;

    // 0x1808deda5: mov r8, qword ptr [rbp - 0x40]
    r8 = v2837;

    // 0x1808deda9: mov rdi, r8
    rdi = v7634;

    // 0x1808dedac: xor rdi, rax
    rdi = v7632;

    // 0x1808dedb3: mov rcx, rdi
    rcx = v7645;

    // 0x1808dedba: mov rsi, rdi
    rsi = v7645;

    // 0x1808dedc4: mov r14, qword ptr [rbp - 0x18]
    r14 = v6917;

    // 0x1808dedcc: add r9, rdx
    r9 = v7616;

    // 0x1808dede4: mov rax, r8
    rax = v7634;

    // 0x1808dede7: xor rax, rdx
    rax = v7710;

    // 0x1808dedee: mov rcx, rax
    rcx = v7721;

    // 0x1808dedf5: mov r10, rax
    r10 = v7721;

    // 0x1808dee23: mov rcx, rdi
    rcx = v7779;

    // 0x1808dee26: mov r9, qword ptr [rbp - 0xa8]
    r9 = v3603;

    // 0x1808dee2d: and rcx, r9
    rcx = t198;

    // 0x1808dee30: add rcx, rcx
    rcx = t199;

    // 0x1808dee33: lea rdx, [rdi + r9]
    rdx = t200;

    // 0x1808dee37: mov rsi, rdx
    rsi = v7806;

    // 0x1808dee3a: sub rdx, rcx
    rdx = t201;

    // 0x1808dee3d: mov r8, r9
    r8 = v7789;

    // 0x1808dee40: shr r8, 0x25
    r8 = t202;

    // 0x1808dee44: mov rcx, rdi
    rcx = v7779;

    // 0x1808dee4b: and r8d, edi
    r8 = t203;

    // 0x1808dee58: mov rdi, r9
    rdi = v7789;

    // 0x1808dee5b: and rdi, rax
    rdi = t204;

    // 0x1808dee5e: and rsi, rax
    rsi = t205;

    // 0x1808dee61: shr r9, 0x26
    r9 = t206;

    // 0x1808dee6c: adc ecx, r9d
    rcx = t207;

    // 0x1808dee6f: and rdx, rax
    rdx = t208;

    // 0x1808dee75: sbb ecx, r8d
    rcx = t209;

    // 0x1808dee82: mov r8, r15
    r8 = v7501;

    // 0x1808dee85: mov rax, qword ptr [rbp - 0x160]
    rax = v5701;

    // 0x1808dee90: shl rcx, 0x26
    rcx = t210;

    // 0x1808dee94: or rcx, rdx
    rcx = t211;

    // 0x1808dee97: mov rax, qword ptr [rbp - 0x180]
    rax = v3538;

    // 0x1808dee9e: sub rax, rcx
    rax = t212;

    // 0x1808deeb9: sub rdx, rcx
    rdx = t213;

    // 0x1808deebc: sub rdx, r12
    rdx = v7979;

    // 0x1808deec9: add r15, rdx
    r15 = t214;

    // 0x1808deecc: add rcx, r12
    rcx = v7941;

    // 0x1808deecf: sub rax, r12
    rax = v7950;

    // 0x1808deed2: mov rdx, r15
    rdx = v7997;

    // 0x1808deed5: mov r12, qword ptr [rbp - 0x10]
    r12 = v6417;

    // 0x1808deedd: mov rbx, r13
    rbx = v7610;

    // 0x1808deee0: mov rsi, r13
    rsi = v7610;

    // 0x1808deee3: or rsi, r11
    rsi = v7560;

    // 0x1808deee6: sub rax, rdx
    rax = v8013;

    // 0x1808deeed: add rcx, rdx
    rcx = v8005;

    // 0x1808deef0: sub r15, rdx
    r15 = v7997;

    // 0x1808deef3: add rcx, rax
    rcx = v8052;

    // 0x1808deef6: sub r15, rax
    r15 = v8060;

    // 0x1808deefd: mov r13, r14
    r13 = v7674;

    // 0x1808def00: add r15, rcx
    r15 = v8068;

    // 0x1808def03: mov rsi, qword ptr [rbp - 0x58]
    rsi = v3551;

    // 0x1808def07: mov rcx, rsi
    rcx = v8098;

    // 0x1808def0a: mov rax, qword ptr [rbp - 0xf0]
    rax = v3644;

    // 0x1808def11: sub rcx, rax
    rcx = v8100;

    // 0x1808def14: mov r11, qword ptr [rbp - 0x20]
    r11 = v6155;

    // 0x1808def18: mov r14, r11
    r14 = v8112;

    // 0x1808def1b: mov rdi, qword ptr [rbp - 0x50]
    rdi = v3190;

    // 0x1808def1f: or r14, rdi
    r14 = v8116;

    // 0x1808def22: imul rcx, r14
    rcx = v8104;

    // 0x1808def30: imul rdx, rsi
    rdx = t215;

    // 0x1808def34: sub rdx, rax
    rdx = v8131;

    // 0x1808def37: lea rsi, [rcx + rax]
    rsi = v8125;

    // 0x1808def3b: sub rdx, rcx
    rdx = t216;

    // 0x1808def3e: mov rax, rbx
    rax = v8029;

    // 0x1808def41: or rax, r12
    rax = v8023;

    // 0x1808def48: add rax, rsi
    rax = v8143;

    // 0x1808def59: add rsi, r8
    rsi = t217;

    // 0x1808def66: mov rax, qword ptr [rbp - 0x90]
    rax = v3577;

    // 0x1808def71: add rsi, rcx
    rsi = t218;

    // 0x1808def8f: mov r9, rdx
    r9 = v8219;

    // 0x1808def92: mov rcx, r11
    rcx = v8112;

    // 0x1808def95: or rcx, r12
    rcx = v8023;

    // 0x1808def9c: mov r8, rbx
    r8 = v8029;

    // 0x1808def9f: or r8, rcx
    r8 = v8231;

    // 0x1808defa2: mov rdx, rdi
    rdx = v8116;

    // 0x1808defa5: mov r12, rdi
    r12 = v8116;

    // 0x1808defa8: or rdx, r13
    rdx = v8258;

    // 0x1808defab: or rdx, r8
    rdx = v8262;

    // 0x1808defae: imul rsi, rdx
    rsi = v8203;

    // 0x1808defb2: add r9, rsi
    r9 = t219;

    // 0x1808defef: mov r9, qword ptr [rbp - 0x188]
    r9 = v3590;

    // 0x1808deff6: mov r10, r9
    r10 = v8330;

    // 0x1808df003: and r10, r11
    r10 = t220;

    // 0x1808df006: lea rax, [rcx + r9]
    rax = t221;

    // 0x1808df00a: and rax, r11
    rax = t222;

    // 0x1808df00d: mov r11, r9
    r11 = v8330;

    // 0x1808df010: shr r11, 0x26
    r11 = t223;

    // 0x1808df01b: adc ecx, r11d
    rcx = t224;

    // 0x1808df028: mov r11, qword ptr [rbp - 0x178]
    r11 = v5829;

    // 0x1808df02f: mov rbx, qword ptr [rbp - 0x58]
    rbx = v3551;

    // 0x1808df044: shl rcx, 0x26
    rcx = t225;

    // 0x1808df048: add rax, r10
    rax = t226;

    // 0x1808df04b: add rax, rcx
    rax = t227;

    // 0x1808df04e: add r10, r9
    r10 = t228;

    // 0x1808df051: imul rax, r12
    rax = v8427;

    // 0x1808df055: sub r10, rax
    r10 = t229;

    // 0x1808df05c: add rax, rsi
    rax = t230;

    // 0x1808df069: add r13, rax
    r13 = t231;

    // 0x1808df06c: add r13, r10
    r13 = v8469;

    // 0x1808df06f: mov rax, qword ptr [rbp - 0x150]
    rax = v6605;

    // 0x1808df08d: mov rdi, qword ptr [rbp - 0x10]
    rdi = v6417;

    // 0x1808df09c: mov r12, qword ptr [rbp - 0x78]
    r12 = v7483;

    // 0x1808df0a0: mov rcx, qword ptr [rbp - 0xa8]
    rcx = v3603;

    // 0x1808df0a7: sub r12, rcx
    r12 = t232;

    // 0x1808df0ae: add r12, rcx
    r12 = v8537;

    // 0x1808df0b1: mov rsi, qword ptr [rbp - 0xb0]
    rsi = v2792;

    // 0x1808df0b8: mov r11, rsi
    r11 = v8559;

    // 0x1808df0bb: mov r9, qword ptr [rbp - 0x88]
    r9 = v7410;

    // 0x1808df0c2: sub r11, r9
    r11 = v8561;

    // 0x1808df0c5: imul r11, rdx
    r11 = v8565;

    // 0x1808df0c9: mov rax, qword ptr [rbp - 0xc0]
    rax = v2794;

    // 0x1808df0d0: mov rcx, rbx
    rcx = v8389;

    // 0x1808df0d3: sub rax, rbx
    rax = t233;

    // 0x1808df0dd: mov rbx, r14
    rbx = v8118;

    // 0x1808df0e0: imul rbx, rax
    rbx = v8581;

    // 0x1808df0f2: add rcx, rbx
    rcx = t234;

    // 0x1808df0f9: sub rax, rcx
    rax = t235;

    // 0x1808df106: add rdx, rax
    rdx = t236;

    // 0x1808df109: lea ecx, [r9 + rsi]
    rcx = t237;

    // 0x1808df10d: add r11, r9
    r11 = v8573;

    // 0x1808df123: and ecx, eax
    rcx = t238;

    // 0x1808df125: mov r10, r9
    r10 = v8563;

    // 0x1808df13b: seta al
    rax = t239;

    // 0x1808df13e: mov r8, qword ptr [rbp - 0x108]
    r8 = v3364;

    // 0x1808df145: add r8d, eax
    r8 = t240;

    // 0x1808df148: add r10d, r8d
    r10 = t240;

    // 0x1808df14b: and esi, r10d
    rsi = t241;

    // 0x1808df14e: shl r10, 0x1e
    r10 = t242;

    // 0x1808df152: or rcx, r10
    rcx = t243;

    // 0x1808df159: add r9b, byte ptr [rbp - 0xb8]
    r9 = t244;

    // 0x1808df162: mov rdi, qword ptr [rbp - 0x190]
    rdi = v2673;

    // 0x1808df169: mov rsi, qword ptr [rbp - 0x38]
    rsi = v6939;

    // 0x1808df170: mov rsi, qword ptr [rbp - 0x68]
    rsi = v7028;

    // 0x1808df178: mov rsi, qword ptr [rbp - 0x70]
    rsi = v7059;

    // 0x1808df180: mov rsi, qword ptr [rbp - 0x80]
    rsi = v7680;

    // 0x1808df18f: mov rsi, qword ptr [rbp - 0x40]
    rsi = v8166;

    // 0x1808df19a: mov rsi, qword ptr [rbp - 0x28]
    rsi = v8280;

    // 0x1808df1ba: mov r12, rdi
    r12 = v8798;

    // 0x1808df1bd: seta sil
    rsi = t245;

    // 0x1808df1c8: sete dil
    rdi = t246;

    // 0x1808df1cc: and al, dil
    rax = t247;

    // 0x1808df1cf: or al, sil
    rax = t248;

    // 0x1808df1d2: add al, r9b
    rax = t249;

    // 0x1808df1df: and rcx, rsi
    rcx = t250;

    // 0x1808df1e2: movzx eax, al
    rax = t251;

    // 0x1808df1e5: shl rax, 0x3c
    rax = t252;

    // 0x1808df1e9: or rcx, rax
    rcx = t253;

    // 0x1808df1f6: imul rax, rcx
    rax = t254;

    // 0x1808df1fa: mov rdi, qword ptr [rbp - 0x10]
    rdi = v8663;

    // 0x1808df1fe: add rbx, rdi
    rbx = v8602;

    // 0x1808df201: mov rcx, qword ptr [rbp - 0xc0]
    rcx = v8581;

    // 0x1808df208: sub rcx, rbx
    rcx = t255;

    // 0x1808df20b: mov rsi, qword ptr [rbp - 0x58]
    rsi = v8615;

    // 0x1808df20f: add rsi, rdi
    rsi = v9010;

    // 0x1808df212: sub rax, rsi
    rax = t256;

    // 0x1808df215: mov r9, qword ptr [rbp - 0x48]
    r9 = v6453;

    // 0x1808df21d: sub rcx, rax
    rcx = v9002;

    // 0x1808df228: sub rdx, rdi
    rdx = v8644;

    // 0x1808df22b: sub rdx, rax
    rdx = v9046;

    // 0x1808df22e: sub rdx, rcx
    rdx = v9054;

    // 0x1808df236: add rax, rsi
    rax = v9012;

    // 0x1808df239: add rax, rcx
    rax = v9074;

    // 0x1808df23c: add rax, rdx
    rax = v9082;

    // 0x1808df247: mov rax, qword ptr [rbp - 0x30]
    rax = v2820;

    // 0x1808df24f: mov rcx, rax
    rcx = v9118;

    // 0x1808df252: mov rdi, qword ptr [rbp - 0x1a8]
    rdi = v2807;

    // 0x1808df259: mov rax, rdi
    rax = v9128;

    // 0x1808df25c: and rax, 0xffffffffffffff00
    rax = t257;

    // 0x1808df265: or rcx, rax
    rcx = t258;

    // 0x1808df272: imul rax, rcx
    rax = t259;

    // 0x1808df280: imul rdx, rcx
    rdx = t260;

    // 0x1808df284: or r14, qword ptr [rbp - 0x170]
    r14 = v8118;

    // 0x1808df28b: add rdi, rdx
    rdi = t261;

    // 0x1808df28e: imul r14, rdi
    r14 = v9167;

    // 0x1808df292: sub rdx, r14
    rdx = t262;

    // 0x1808df295: mov r8, qword ptr [rbp - 0xf8]
    r8 = v4782;

    // 0x1808df29c: lea rcx, [rdx + r8]
    rcx = v9179;

    // 0x1808df2b6: add rsi, rdx
    rsi = v9179;

    // 0x1808df2b9: sub rdi, r14
    rdi = t263;

    // 0x1808df2bc: sub rdi, rcx
    rdi = v9209;

    // 0x1808df2bf: add r14, rax
    r14 = t264;

    // 0x1808df2c2: sub rsi, rcx
    rsi = v9201;

    // 0x1808df2c5: add r14, rcx
    r14 = v9225;

    // 0x1808df2cc: sub rdi, rsi
    rdi = v9217;

    // 0x1808df2cf: add r14, rsi
    r14 = v9241;

    // 0x1808df2d2: mov r11, qword ptr [rbp - 0x60]
    r11 = v6987;

    // 0x1808df2da: add r14, rdi
    r14 = v9261;

    // 0x1808df2e7: mov rsi, qword ptr [rbp - 0x198]
    rsi = v3629;

    // 0x1808df2ee: sub rsi, rax
    rsi = v9287;

    // 0x1808df2f6: mov rdi, qword ptr [rbp - 0x1a0]
    rdi = v3616;

    // 0x1808df2fd: sbb rdi, rcx
    rdi = v9299;

    // 0x1808df300: mov r8, qword ptr [rbp - 0x168]
    r8 = v6521;

    // 0x1808df30e: mov rdx, qword ptr [rbp - 0x98]
    rdx = v3256;

    // 0x1808df320: mov r10, r8
    r10 = v9329;

    // 0x1808df323: mov r8, qword ptr [rbp - 0xa0]
    r8 = v4018;

    // 0x1808df334: or r8, r10
    r8 = v9336;

    // 0x1808df346: or r8, rdx
    r8 = v9379;

    // 0x1808df349: mov rdx, rdi
    rdx = v9301;

    // 0x1808df354: add r8, rax
    r8 = v9285;

    // 0x1808df37c: mov rdx, qword ptr [rbp - 0x110]
    rdx = v3473;

    // 0x1808df394: add rcx, rax
    rcx = v9468;

    // 0x1808df3d0: mov rdx, qword ptr [rbp - 0x50]
    rdx = v3190;

    // 0x1808df3d4: imul rax, rdx
    rax = v9523;

    // 0x1808df3e2: imul rcx, rdx
    rcx = v9531;

    // 0x1808df3f9: sub rcx, rsi
    rcx = v9533;

    // 0x1808df40d: sub rcx, rdi
    rcx = v9545;

    // 0x1808df41e: add rax, rsi
    rax = v9587;

    // 0x1808df421: add rax, rdi
    rax = v9595;

    // 0x1808df424: add rax, rcx
    rax = v9603;

    // 0x1808df43f: pop rbp
    rbp = v2057;

    // 0x1803e09f9: mov rsp, r12
    rsp = v8922;

    // 0x180390039: mov rdi, qword ptr [rsp + 0x10]
    rdi = v8813;

    // 0x18039003e: movups xmm2, xmmword ptr [rsp + 0x20]
    zmm2 = 0x0;

    // 0x180390043: movups xmm3, xmmword ptr [rsp + 0x30]
    zmm3 = 0x0;

    // 0x180390048: mov r8, qword ptr [rsp + 0x40]
    r8 = v8826;

    // 0x18039004d: movups xmm11, xmmword ptr [rsp + 0x48]
    zmm11 = 0x0;

    // 0x180390053: movups xmm8, xmmword ptr [rsp + 0x60]
    zmm8 = 0x0;

    // 0x180390059: movups xmm7, xmmword ptr [rsp + 0x70]
    zmm7 = 0x0;

    // 0x18039005e: mov rcx, qword ptr [rsp + 0x80]
    rcx = v8839;

    // 0x180390066: mov rdx, qword ptr [rsp + 0x88]
    rdx = v8090;

    // 0x18039006e: mov r11, qword ptr [rsp + 0x90]
    r11 = 0x0;

    // 0x180390076: movups xmm10, xmmword ptr [rsp + 0x98]
    zmm10 = 0x0;

    // 0x18039007f: mov r15, qword ptr [rsp + 0xa8]
    r15 = v8863;

    // 0x180390087: movups xmm13, xmmword ptr [rsp + 0xb0]
    zmm13 = 0x0;

    // 0x180390090: mov r14, qword ptr [rsp + 0xc0]
    r14 = v8876;

    // 0x180390098: mov r9, qword ptr [rsp + 0xd0]
    r9 = v2051;

    // 0x1803900a0: movups xmm14, xmmword ptr [rsp + 0xd8]
    zmm14 = 0x0;

    // 0x1803900a9: movups xmm4, xmmword ptr [rsp + 0xe8]
    zmm4 = 0x0;

    // 0x1803900b1: mov rbx, qword ptr [rsp + 0xf8]
    rbx = v8477;

    // 0x1803900c1: movups xmm15, xmmword ptr [rsp + 0x108]
    zmm15 = 0x0;

    // 0x1803900ca: movups xmm5, xmmword ptr [rsp + 0x118]
    zmm5 = 0x0;

    // 0x1803900d2: mov rsi, qword ptr [rsp + 0x128]
    rsi = v8551;

    // 0x1803900da: movups xmm9, xmmword ptr [rsp + 0x130]
    zmm9 = 0x0;

    // 0x1803900e3: mov r13, qword ptr [rsp + 0x140]
    r13 = v8655;

    // 0x1803900eb: movups xmm1, xmmword ptr [rsp + 0x148]
    zmm1 = 0x0;

    // 0x1803900f3: movups xmm6, xmmword ptr [rsp + 0x158]
    zmm6 = 0x0;

    // 0x1803900fb: movups xmm12, xmmword ptr [rsp + 0x168]
    zmm12 = 0x0;

    // 0x180390104: mov rax, qword ptr [rsp + 0x178]
    rax = v9090;

    // 0x18039010c: mov rbp, qword ptr [rsp + 0x180]
    rbp = v9275;

    // 0x180390114: movups xmm0, xmmword ptr [rsp + 0x188]
    zmm0 = 0x0;

    // 0x1801a2687: mov rbx, rdx
    rbx = v9679;

    // 0x1801a268a: mov rax, rcx
    rax = v9677;

    // 0x1801a26a1: mov r8, rbx
    r8 = v9845;

    // 0x1801a26a4: imul r8, rdx
    r8 = t265;

    // 0x1801a26a8: mov r13, r8
    r13 = v9855;

    // 0x1801a26ab: shr r13, 0x20
    r13 = t266;

    // 0x1801a26af: mov rcx, r8
    rcx = v9855;

    // 0x1801a26b2: shr rcx, 0x3c
    rcx = t267;

    // 0x1801a26b6: shr r13, cl
    r13 = t268;

    // 0x1801a26c3: movabs r15, 0xea7f9dba1b587db
    r15 = 0xea7f9dba1b587db;

    // 0x1801a26cd: xor r13, r8
    r13 = t269;

    // 0x1801a26d0: imul r13, rdx
    r13 = t270;

    // 0x1801a26d4: xor r13, rbx
    r13 = t271;

    // 0x1801a26e6: lea r14, [rsp + 0x90]
    r14 = 0x7fff001fefb0;

    // 0x1801a26fb: imul rax, r13
    rax = t272;

    // 0x1801a2706: neg rax
    rax = t273;

    // 0x1801a2709: mov rcx, qword ptr [rcx + rax]
    rcx = 0x0;

    // 0x1801a2717: imul rax, r13
    rax = t274;

    // 0x1801a2722: neg rax
    rax = t275;

    // 0x1801a2725: mov r12, qword ptr [rdx + rax]
    r12 = 0x0;

    // 0x1801a2729: imul r9, r13
    r9 = t276;

    // 0x1801a2739: mov rdx, r9
    rdx = v9968;

    // 0x1801a273c: neg rdx
    rdx = t277;

    // 0x1801a273f: mov rdx, qword ptr [rax + rdx]
    rdx = 0x0;

    // 0x1801a274d: imul rax, r13
    rax = t278;

    // 0x1801a275b: xor rsi, rbx
    rsi = t279;

    // 0x1801a275e: xor rsi, rax
    rsi = t280;

    // 0x1801a2761: imul r10, r13
    r10 = t281;

    // 0x1801a2774: sub rax, r10
    rax = t282;

    // 0x1801a2777: mov r8, rsi
    r8 = v10012;

    // 0x1801a277a: call rax
    rsp = 0x7fff001fef18;

    // 0x180390136: mov qword ptr [rsp + 0x10], rdi
    *(uint8_t*)0x7fff001fee4f = t283;
    *(uint8_t*)0x7fff001fee4e = t284;
    *(uint8_t*)0x7fff001fee4d = t285;
    *(uint8_t*)0x7fff001fee4c = t286;
    *(uint8_t*)0x7fff001fee4b = t287;
    *(uint8_t*)0x7fff001fee4a = t288;
    *(uint8_t*)0x7fff001fee49 = t289;
    *(uint64_t*)0x7fff001fee48 = v2059;

    // 0x18039013e: mov qword ptr [rsp + 0x20], rax
    *(uint8_t*)0x7fff001fee57 = 0x0;
    *(uint8_t*)0x7fff001fee56 = 0x0;
    *(uint8_t*)0x7fff001fee55 = 0x0;
    *(uint8_t*)0x7fff001fee54 = 0x0;
    *(uint8_t*)0x7fff001fee53 = 0x0;
    *(uint8_t*)0x7fff001fee52 = 0x0;
    *(uint8_t*)0x7fff001fee51 = 0x0;
    *(uint64_t*)0x7fff001fee50 = v2109;

    // 0x180390144: movups xmmword ptr [rsp + 0x20], xmm2
    *(uint8_t*)0x7fff001fee67 = 0x0;
    *(uint8_t*)0x7fff001fee66 = 0x0;
    *(uint8_t*)0x7fff001fee65 = 0x0;
    *(uint8_t*)0x7fff001fee64 = 0x0;
    *(uint8_t*)0x7fff001fee63 = 0x0;
    *(uint8_t*)0x7fff001fee62 = 0x0;
    *(uint8_t*)0x7fff001fee61 = 0x0;
    *(uint8_t*)0x7fff001fee60 = 0x0;
    *(uint8_t*)0x7fff001fee5f = 0x0;
    *(uint8_t*)0x7fff001fee5e = 0x0;
    *(uint8_t*)0x7fff001fee5d = 0x0;
    *(uint8_t*)0x7fff001fee5c = 0x0;
    *(uint8_t*)0x7fff001fee5b = 0x0;
    *(uint8_t*)0x7fff001fee5a = 0x0;
    *(uint8_t*)0x7fff001fee59 = 0x0;
    *(uint128_t*)0x7fff001fee58 = 0x0;

    // 0x180390149: movups xmmword ptr [rsp + 0x30], xmm3
    *(uint8_t*)0x7fff001fee77 = 0x0;
    *(uint8_t*)0x7fff001fee76 = 0x0;
    *(uint8_t*)0x7fff001fee75 = 0x0;
    *(uint8_t*)0x7fff001fee74 = 0x0;
    *(uint8_t*)0x7fff001fee73 = 0x0;
    *(uint8_t*)0x7fff001fee72 = 0x0;
    *(uint8_t*)0x7fff001fee71 = 0x0;
    *(uint8_t*)0x7fff001fee70 = 0x0;
    *(uint8_t*)0x7fff001fee6f = 0x0;
    *(uint8_t*)0x7fff001fee6e = 0x0;
    *(uint8_t*)0x7fff001fee6d = 0x0;
    *(uint8_t*)0x7fff001fee6c = 0x0;
    *(uint8_t*)0x7fff001fee6b = 0x0;
    *(uint8_t*)0x7fff001fee6a = 0x0;
    *(uint8_t*)0x7fff001fee69 = 0x0;
    *(uint128_t*)0x7fff001fee68 = 0x0;

    // 0x18039014e: mov qword ptr [rsp + 0x40], r8
    *(uint8_t*)0x7fff001fee7f = t290;
    *(uint8_t*)0x7fff001fee7e = t291;
    *(uint8_t*)0x7fff001fee7d = t292;
    *(uint8_t*)0x7fff001fee7c = t293;
    *(uint8_t*)0x7fff001fee7b = t294;
    *(uint8_t*)0x7fff001fee7a = t295;
    *(uint8_t*)0x7fff001fee79 = t296;
    *(uint64_t*)0x7fff001fee78 = v2050;

    // 0x180390153: movups xmmword ptr [rsp + 0x48], xmm11
    *(uint8_t*)0x7fff001fee8f = 0x0;
    *(uint8_t*)0x7fff001fee8e = 0x0;
    *(uint8_t*)0x7fff001fee8d = 0x0;
    *(uint8_t*)0x7fff001fee8c = 0x0;
    *(uint8_t*)0x7fff001fee8b = 0x0;
    *(uint8_t*)0x7fff001fee8a = 0x0;
    *(uint8_t*)0x7fff001fee89 = 0x0;
    *(uint8_t*)0x7fff001fee88 = 0x0;
    *(uint8_t*)0x7fff001fee87 = 0x0;
    *(uint8_t*)0x7fff001fee86 = 0x0;
    *(uint8_t*)0x7fff001fee85 = 0x0;
    *(uint8_t*)0x7fff001fee84 = 0x0;
    *(uint8_t*)0x7fff001fee83 = 0x0;
    *(uint8_t*)0x7fff001fee82 = 0x0;
    *(uint8_t*)0x7fff001fee81 = 0x0;
    *(uint128_t*)0x7fff001fee80 = 0x0;

    // 0x180390247: push rax
    *(uint8_t*)0x7fff001fee2c = 0x0;
    *(uint8_t*)0x7fff001fee2b = 0x0;
    *(uint8_t*)0x7fff001fee2a = 0x0;
    *(uint8_t*)0x7fff001fee29 = 0x0;
    *(uint64_t*)0x7fff001fee28 = v2123;

    // 0x180390248: push rbx
    *(uint8_t*)0x7fff001fee27 = t297;
    *(uint8_t*)0x7fff001fee26 = t298;
    *(uint8_t*)0x7fff001fee25 = t299;
    *(uint8_t*)0x7fff001fee24 = t300;
    *(uint8_t*)0x7fff001fee23 = t301;
    *(uint8_t*)0x7fff001fee22 = t302;
    *(uint8_t*)0x7fff001fee21 = t303;
    *(uint64_t*)0x7fff001fee20 = v2056;

    // 0x180390259: mov qword ptr [rsp + 0x70], rbx
    *(uint8_t*)0x7fff001fee97 = 0x0;
    *(uint8_t*)0x7fff001fee96 = 0x0;
    *(uint8_t*)0x7fff001fee95 = 0x0;
    *(uint8_t*)0x7fff001fee94 = 0x1;
    *(uint8_t*)0x7fff001fee93 = 0x7f;
    *(uint8_t*)0x7fff001fee92 = 0xff;
    *(uint8_t*)0x7fff001fee91 = 0xb6;
    *(uint64_t*)0x7fff001fee90 = v2234;

    // 0x18039015e: movups xmmword ptr [rsp + 0x60], xmm8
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

    // 0x180390164: movups xmmword ptr [rsp + 0x70], xmm7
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

    // 0x180390169: mov qword ptr [rsp + 0x80], rcx
    *(uint8_t*)0x7fff001feebf = t304;
    *(uint8_t*)0x7fff001feebe = t305;
    *(uint8_t*)0x7fff001feebd = t306;
    *(uint8_t*)0x7fff001feebc = t307;
    *(uint8_t*)0x7fff001feebb = t308;
    *(uint8_t*)0x7fff001feeba = t309;
    *(uint8_t*)0x7fff001feeb9 = t310;
    *(uint64_t*)0x7fff001feeb8 = v2048;

    // 0x180390171: mov qword ptr [rsp + 0x88], rdx
    *(uint8_t*)0x7fff001feec7 = t311;
    *(uint8_t*)0x7fff001feec6 = t312;
    *(uint8_t*)0x7fff001feec5 = t313;
    *(uint8_t*)0x7fff001feec4 = t314;
    *(uint8_t*)0x7fff001feec3 = t315;
    *(uint8_t*)0x7fff001feec2 = t316;
    *(uint8_t*)0x7fff001feec1 = t317;
    *(uint64_t*)0x7fff001feec0 = v2049;

    // 0x180390179: mov qword ptr [rsp + 0x90], r11
    *(uint8_t*)0x7fff001feecf = 0x0;
    *(uint8_t*)0x7fff001feece = 0x0;
    *(uint8_t*)0x7fff001feecd = 0x0;
    *(uint8_t*)0x7fff001feecc = 0x0;
    *(uint8_t*)0x7fff001feecb = 0x0;
    *(uint8_t*)0x7fff001feeca = 0x0;
    *(uint8_t*)0x7fff001feec9 = 0x0;
    *(uint64_t*)0x7fff001feec8 = 0x0;

    // 0x180390181: movups xmmword ptr [rsp + 0x98], xmm10
    *(uint8_t*)0x7fff001feedf = 0x0;
    *(uint8_t*)0x7fff001feede = 0x0;
    *(uint8_t*)0x7fff001feedd = 0x0;
    *(uint8_t*)0x7fff001feedc = 0x0;
    *(uint8_t*)0x7fff001feedb = 0x0;
    *(uint8_t*)0x7fff001feeda = 0x0;
    *(uint8_t*)0x7fff001feed9 = 0x0;
    *(uint8_t*)0x7fff001feed8 = 0x0;
    *(uint8_t*)0x7fff001feed7 = 0x0;
    *(uint8_t*)0x7fff001feed6 = 0x0;
    *(uint8_t*)0x7fff001feed5 = 0x0;
    *(uint8_t*)0x7fff001feed4 = 0x0;
    *(uint8_t*)0x7fff001feed3 = 0x0;
    *(uint8_t*)0x7fff001feed2 = 0x0;
    *(uint8_t*)0x7fff001feed1 = 0x0;
    *(uint128_t*)0x7fff001feed0 = 0x0;

    // 0x18039018a: mov qword ptr [rsp + 0xa8], r15
    *(uint8_t*)0x7fff001feee7 = t318;
    *(uint8_t*)0x7fff001feee6 = t319;
    *(uint8_t*)0x7fff001feee5 = t320;
    *(uint8_t*)0x7fff001feee4 = t321;
    *(uint8_t*)0x7fff001feee3 = t322;
    *(uint8_t*)0x7fff001feee2 = t323;
    *(uint8_t*)0x7fff001feee1 = t324;
    *(uint64_t*)0x7fff001feee0 = v2055;

    // 0x180390192: movups xmmword ptr [rsp + 0xb0], xmm13
    *(uint8_t*)0x7fff001feef7 = 0x0;
    *(uint8_t*)0x7fff001feef6 = 0x0;
    *(uint8_t*)0x7fff001feef5 = 0x0;
    *(uint8_t*)0x7fff001feef4 = 0x0;
    *(uint8_t*)0x7fff001feef3 = 0x0;
    *(uint8_t*)0x7fff001feef2 = 0x0;
    *(uint8_t*)0x7fff001feef1 = 0x0;
    *(uint8_t*)0x7fff001feef0 = 0x0;
    *(uint8_t*)0x7fff001feeef = 0x0;
    *(uint8_t*)0x7fff001feeee = 0x0;
    *(uint8_t*)0x7fff001feeed = 0x0;
    *(uint8_t*)0x7fff001feeec = 0x0;
    *(uint8_t*)0x7fff001feeeb = 0x0;
    *(uint8_t*)0x7fff001feeea = 0x0;
    *(uint8_t*)0x7fff001feee9 = 0x0;
    *(uint128_t*)0x7fff001feee8 = 0x0;

    // 0x18039019b: mov qword ptr [rsp + 0xc0], r14
    *(uint8_t*)0x7fff001feeff = t325;
    *(uint8_t*)0x7fff001feefe = t326;
    *(uint8_t*)0x7fff001feefd = t327;
    *(uint8_t*)0x7fff001feefc = t328;
    *(uint8_t*)0x7fff001feefb = t329;
    *(uint8_t*)0x7fff001feefa = t330;
    *(uint8_t*)0x7fff001feef9 = t331;
    *(uint64_t*)0x7fff001feef8 = v2054;

    // 0x1803901a3: push rax
    *(uint64_t*)0x7fff001fee30 = v2250;

    // 0x1803901ac: mov qword ptr [rsp + 0xd0], rax
    *(uint8_t*)0x7fff001fef07 = 0x0;
    *(uint8_t*)0x7fff001fef06 = 0x0;
    *(uint8_t*)0x7fff001fef05 = 0x7f;
    *(uint8_t*)0x7fff001fef04 = 0xff;
    *(uint8_t*)0x7fff001fef03 = 0x0;
    *(uint8_t*)0x7fff001fef02 = 0x1f;
    *(uint8_t*)0x7fff001fef01 = 0xf0;
    *(uint64_t*)0x7fff001fef00 = v2398;

    // 0x1803901b5: mov qword ptr [rsp + 0xd0], r9
    *(uint8_t*)0x7fff001fef0f = t332;
    *(uint8_t*)0x7fff001fef0e = t333;
    *(uint8_t*)0x7fff001fef0d = t334;
    *(uint8_t*)0x7fff001fef0c = t335;
    *(uint8_t*)0x7fff001fef0b = t336;
    *(uint8_t*)0x7fff001fef0a = t337;
    *(uint8_t*)0x7fff001fef09 = t338;
    *(uint64_t*)0x7fff001fef08 = v2051;

    // 0x1803901bd: movups xmmword ptr [rsp + 0xd8], xmm14
    *(uint8_t*)0x7fff001fef17 = 0x0;
    *(uint8_t*)0x7fff001fef16 = 0x0;
    *(uint8_t*)0x7fff001fef15 = 0x0;
    *(uint8_t*)0x7fff001fef14 = 0x0;
    *(uint8_t*)0x7fff001fef13 = 0x0;
    *(uint8_t*)0x7fff001fef12 = 0x0;
    *(uint8_t*)0x7fff001fef11 = 0x0;
    *(uint128_t*)0x7fff001fef10 = 0x0;

    // 0x1803901c6: movups xmmword ptr [rsp + 0xe8], xmm4
    *(uint8_t*)0x7fff001fef2f = 0x0;
    *(uint8_t*)0x7fff001fef2e = 0x0;
    *(uint8_t*)0x7fff001fef2d = 0x0;
    *(uint8_t*)0x7fff001fef2c = 0x0;
    *(uint8_t*)0x7fff001fef2b = 0x0;
    *(uint8_t*)0x7fff001fef2a = 0x0;
    *(uint8_t*)0x7fff001fef29 = 0x0;
    *(uint8_t*)0x7fff001fef28 = 0x0;
    *(uint8_t*)0x7fff001fef27 = 0x0;
    *(uint8_t*)0x7fff001fef26 = 0x0;
    *(uint8_t*)0x7fff001fef25 = 0x0;
    *(uint8_t*)0x7fff001fef24 = 0x0;
    *(uint8_t*)0x7fff001fef23 = 0x0;
    *(uint8_t*)0x7fff001fef22 = 0x0;
    *(uint8_t*)0x7fff001fef21 = 0x0;
    *(uint128_t*)0x7fff001fef20 = 0x0;

    // 0x1803901ce: mov qword ptr [rsp + 0xf8], rbx
    *(uint8_t*)0x7fff001fef37 = t339;
    *(uint8_t*)0x7fff001fef36 = t340;
    *(uint8_t*)0x7fff001fef35 = t341;
    *(uint8_t*)0x7fff001fef34 = t342;
    *(uint8_t*)0x7fff001fef33 = t343;
    *(uint8_t*)0x7fff001fef32 = t344;
    *(uint8_t*)0x7fff001fef31 = t345;
    *(uint64_t*)0x7fff001fef30 = v2247;

    // 0x1803901d6: mov qword ptr [rsp + 0x100], r12
    *(uint8_t*)0x7fff001fef3f = 0x0;
    *(uint8_t*)0x7fff001fef3e = 0x0;
    *(uint8_t*)0x7fff001fef3d = 0x60;
    *(uint8_t*)0x7fff001fef3c = 0x0;
    *(uint8_t*)0x7fff001fef3b = 0x0;
    *(uint8_t*)0x7fff001fef3a = 0x0;
    *(uint8_t*)0x7fff001fef39 = 0x4;
    *(uint64_t*)0x7fff001fef38 = 0x600000000400;

    // 0x1803901de: movups xmmword ptr [rsp + 0x108], xmm15
    *(uint8_t*)0x7fff001fef4f = 0x0;
    *(uint8_t*)0x7fff001fef4e = 0x0;
    *(uint8_t*)0x7fff001fef4d = 0x0;
    *(uint8_t*)0x7fff001fef4c = 0x0;
    *(uint8_t*)0x7fff001fef4b = 0x0;
    *(uint8_t*)0x7fff001fef4a = 0x0;
    *(uint8_t*)0x7fff001fef49 = 0x0;
    *(uint8_t*)0x7fff001fef48 = 0x0;
    *(uint8_t*)0x7fff001fef47 = 0x0;
    *(uint8_t*)0x7fff001fef46 = 0x0;
    *(uint8_t*)0x7fff001fef45 = 0x0;
    *(uint8_t*)0x7fff001fef44 = 0x0;
    *(uint8_t*)0x7fff001fef43 = 0x0;
    *(uint8_t*)0x7fff001fef42 = 0x0;
    *(uint8_t*)0x7fff001fef41 = 0x0;
    *(uint128_t*)0x7fff001fef40 = 0x0;

    // 0x1803901e7: movups xmmword ptr [rsp + 0x118], xmm5
    *(uint8_t*)0x7fff001fef57 = 0x0;
    *(uint8_t*)0x7fff001fef56 = 0x0;
    *(uint8_t*)0x7fff001fef55 = 0x0;
    *(uint8_t*)0x7fff001fef54 = 0x0;
    *(uint8_t*)0x7fff001fef53 = 0x0;
    *(uint8_t*)0x7fff001fef52 = 0x0;
    *(uint8_t*)0x7fff001fef51 = 0x0;
    *(uint128_t*)0x7fff001fef50 = 0x0;

    // 0x1803901ef: mov qword ptr [rsp + 0x128], rsi
    *(uint8_t*)0x7fff001fef67 = t346;
    *(uint8_t*)0x7fff001fef66 = t347;
    *(uint8_t*)0x7fff001fef65 = t348;
    *(uint8_t*)0x7fff001fef64 = t349;
    *(uint8_t*)0x7fff001fef63 = t350;
    *(uint8_t*)0x7fff001fef62 = t351;
    *(uint8_t*)0x7fff001fef61 = t352;
    *(uint64_t*)0x7fff001fef60 = v2058;

    // 0x1803901f7: movups xmmword ptr [rsp + 0x130], xmm9
    *(uint8_t*)0x7fff001fef77 = 0x0;
    *(uint8_t*)0x7fff001fef76 = 0x0;
    *(uint8_t*)0x7fff001fef75 = 0x0;
    *(uint8_t*)0x7fff001fef74 = 0x0;
    *(uint8_t*)0x7fff001fef73 = 0x0;
    *(uint8_t*)0x7fff001fef72 = 0x0;
    *(uint8_t*)0x7fff001fef71 = 0x0;
    *(uint8_t*)0x7fff001fef70 = 0x0;
    *(uint8_t*)0x7fff001fef6f = 0x0;
    *(uint8_t*)0x7fff001fef6e = 0x0;
    *(uint8_t*)0x7fff001fef6d = 0x0;
    *(uint8_t*)0x7fff001fef6c = 0x0;
    *(uint8_t*)0x7fff001fef6b = 0x0;
    *(uint8_t*)0x7fff001fef6a = 0x0;
    *(uint8_t*)0x7fff001fef69 = 0x0;
    *(uint128_t*)0x7fff001fef68 = 0x0;

    // 0x180390200: mov qword ptr [rsp + 0x140], r13
    *(uint8_t*)0x7fff001fef7f = t353;
    *(uint8_t*)0x7fff001fef7e = t354;
    *(uint8_t*)0x7fff001fef7d = t355;
    *(uint8_t*)0x7fff001fef7c = t356;
    *(uint8_t*)0x7fff001fef7b = t357;
    *(uint8_t*)0x7fff001fef7a = t358;
    *(uint8_t*)0x7fff001fef79 = t359;
    *(uint64_t*)0x7fff001fef78 = v2053;

    // 0x180390208: movups xmmword ptr [rsp + 0x148], xmm1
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

    // 0x180390210: movups xmmword ptr [rsp + 0x158], xmm6
    *(uint8_t*)0x7fff001fef9f = 0x0;
    *(uint8_t*)0x7fff001fef9e = 0x0;
    *(uint8_t*)0x7fff001fef9d = 0x0;
    *(uint8_t*)0x7fff001fef9c = 0x0;
    *(uint8_t*)0x7fff001fef9b = 0x0;
    *(uint8_t*)0x7fff001fef9a = 0x0;
    *(uint8_t*)0x7fff001fef99 = 0x0;
    *(uint8_t*)0x7fff001fef98 = 0x0;
    *(uint8_t*)0x7fff001fef97 = 0x0;
    *(uint8_t*)0x7fff001fef96 = 0x0;
    *(uint8_t*)0x7fff001fef95 = 0x0;
    *(uint8_t*)0x7fff001fef94 = 0x0;
    *(uint8_t*)0x7fff001fef93 = 0x0;
    *(uint8_t*)0x7fff001fef92 = 0x0;
    *(uint8_t*)0x7fff001fef91 = 0x0;
    *(uint128_t*)0x7fff001fef90 = 0x0;

    // 0x180390218: movups xmmword ptr [rsp + 0x168], xmm12
    *(uint128_t*)0x7fff001fefa0 = 0x0;

    // 0x180390221: mov qword ptr [rsp + 0x178], rax
    *(uint64_t*)0x7fff001fefb0 = v2411;

    // 0x180390229: mov qword ptr [rsp + 0x180], rbp
    *(uint8_t*)0x7fff001fefbf = t360;
    *(uint8_t*)0x7fff001fefbe = t361;
    *(uint8_t*)0x7fff001fefbd = t362;
    *(uint8_t*)0x7fff001fefbc = t363;
    *(uint8_t*)0x7fff001fefbb = t364;
    *(uint8_t*)0x7fff001fefba = t365;
    *(uint8_t*)0x7fff001fefb9 = t366;
    *(uint64_t*)0x7fff001fefb8 = v2057;

    // 0x180390231: movups xmmword ptr [rsp + 0x188], xmm0
    *(uint128_t*)0x7fff001fefc0 = 0x0;

    // 0x1803d176c: mov qword ptr [r12], rax
    *(uint64_t*)0x7fff001fee40 = v2677;

    // 0x1800f4393: mov qword ptr [r12], rcx
    *(uint64_t*)0x7fff001fee40 = v2710;

    // 0x1800f43a4: mov qword ptr [r12 + 0x198], rdx
    *(uint64_t*)0x7fff001fefd8 = v2731;

    // 0x1808ddefd: push rbp
    *(uint8_t*)0x7fff001fee37 = t360;
    *(uint8_t*)0x7fff001fee36 = t361;
    *(uint8_t*)0x7fff001fee35 = t362;
    *(uint8_t*)0x7fff001fee34 = t363;
    *(uint8_t*)0x7fff001fee33 = t364;
    *(uint8_t*)0x7fff001fee32 = t365;
    *(uint8_t*)0x7fff001fee31 = t366;
    *(uint64_t*)0x7fff001fee30 = v2057;

    // 0x1808ddf18: mov qword ptr [rbp - 0xc0], rax
    *(uint64_t*)0x7fff001fed70 = v2794;

    // 0x1808ddf27: mov qword ptr [rbp - 0x1a8], r9
    *(uint8_t*)0x7fff001fec8f = t367;
    *(uint8_t*)0x7fff001fec8e = t368;
    *(uint8_t*)0x7fff001fec8d = t369;
    *(uint8_t*)0x7fff001fec8c = t370;
    *(uint8_t*)0x7fff001fec8b = t371;
    *(uint8_t*)0x7fff001fec8a = t372;
    *(uint8_t*)0x7fff001fec89 = t373;
    *(uint64_t*)0x7fff001fec88 = v2807;

    // 0x1808ddfbd: mov qword ptr [rbp - 0x40], r10
    *(uint64_t*)0x7fff001fedf0 = v2837;

    // 0x1808ddff4: mov qword ptr [rbp - 0x10], rbx
    *(uint64_t*)0x7fff001fee20 = v2933;

    // 0x1808de00b: mov qword ptr [rbp - 0x38], rsi
    *(uint8_t*)0x7fff001fedff = t374;
    *(uint8_t*)0x7fff001fedfe = t375;
    *(uint8_t*)0x7fff001fedfd = t376;
    *(uint8_t*)0x7fff001fedfc = t377;
    *(uint8_t*)0x7fff001fedfb = t378;
    *(uint8_t*)0x7fff001fedfa = t379;
    *(uint8_t*)0x7fff001fedf9 = t380;
    *(uint64_t*)0x7fff001fedf8 = v3050;

    // 0x1808de021: mov qword ptr [rbp - 0x88], rax
    *(uint64_t*)0x7fff001feda8 = v3088;

    // 0x1808de067: mov qword ptr [rbp - 0x80], rax
    *(uint64_t*)0x7fff001fedb0 = v3168;

    // 0x1808de075: mov qword ptr [rbp - 0x50], rcx
    *(uint8_t*)0x7fff001fede7 = 0x0;
    *(uint8_t*)0x7fff001fede6 = 0x0;
    *(uint8_t*)0x7fff001fede5 = 0x0;
    *(uint8_t*)0x7fff001fede4 = 0x0;
    *(uint8_t*)0x7fff001fede3 = 0x0;
    *(uint8_t*)0x7fff001fede2 = 0x0;
    *(uint8_t*)0x7fff001fede1 = 0x0;
    *(uint64_t*)0x7fff001fede0 = v3190;

    // 0x1808de08b: mov qword ptr [rbp - 0x30], r11
    *(uint8_t*)0x7fff001fee07 = 0x62;
    *(uint8_t*)0x7fff001fee06 = 0x9d;
    *(uint8_t*)0x7fff001fee05 = 0xb2;
    *(uint8_t*)0x7fff001fee04 = 0x56;
    *(uint8_t*)0x7fff001fee03 = 0xad;
    *(uint8_t*)0x7fff001fee02 = 0x28;
    *(uint8_t*)0x7fff001fee01 = 0x1e;
    *(uint64_t*)0x7fff001fee00 = v2820;

    // 0x1808de08f: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8bc42af60e0fb977;

    // 0x1808de092: setb byte ptr [rbp - 1]
    *(uint8_t*)0x7fff001fee2f = 0x1;

    // 0x1808de0a2: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x8bc42af60e0fb978;

    // 0x1808de0b3: mov qword ptr [rbp - 0x20], r15
    *(uint8_t*)0x7fff001fee17 = t381;
    *(uint8_t*)0x7fff001fee16 = t382;
    *(uint8_t*)0x7fff001fee15 = t383;
    *(uint8_t*)0x7fff001fee14 = t384;
    *(uint8_t*)0x7fff001fee13 = t385;
    *(uint8_t*)0x7fff001fee12 = t386;
    *(uint8_t*)0x7fff001fee11 = t387;
    *(uint64_t*)0x7fff001fee10 = v2999;

    // 0x1808de0cd: mov qword ptr [rbp - 0x98], rdi
    *(uint8_t*)0x7fff001fed9f = 0x0;
    *(uint8_t*)0x7fff001fed9e = 0x0;
    *(uint8_t*)0x7fff001fed9d = 0x0;
    *(uint8_t*)0x7fff001fed9c = 0x0;
    *(uint8_t*)0x7fff001fed9b = 0x0;
    *(uint8_t*)0x7fff001fed9a = 0x0;
    *(uint8_t*)0x7fff001fed99 = 0x0;
    *(uint64_t*)0x7fff001fed98 = v3256;

    // 0x1808de0dc: mov eax, r14d
    *(bytes<0>*)<sym> = t388;

    // 0x1808de0df: and eax, ebx
    *(bytes<0>*)<sym> = t389;

    // 0x1808de0e1: lea ecx, [r14 + 0x3c]
    *(bytes<0>*)<sym> = t390;

    // 0x1808de0e5: and ecx, ebx
    *(bytes<0>*)<sym> = t391;

    // 0x1808de0ee: mov esi, r11d
    *(bytes<0>*)<sym> = t392;

    // 0x1808de0f1: and esi, ebx
    *(bytes<0>*)<sym> = t393;

    // 0x1808de0f3: cmp ecx, eax
    *(bytes<0>*)<sym> = t394;

    // 0x1808de0f5: mov eax, r11d
    *(bytes<0>*)<sym> = t392;

    // 0x1808de0f8: mov qword ptr [rbp - 0x108], r11
    *(uint8_t*)0x7fff001fed2f = t395;
    *(uint8_t*)0x7fff001fed2e = t396;
    *(uint8_t*)0x7fff001fed2d = t397;
    *(uint8_t*)0x7fff001fed2c = t398;
    *(uint8_t*)0x7fff001fed2b = t399;
    *(uint8_t*)0x7fff001fed2a = t400;
    *(uint8_t*)0x7fff001fed29 = t401;
    *(uint64_t*)0x7fff001fed28 = v3364;

    // 0x1808de0ff: adc eax, 0
    *(bytes<0>*)<sym> = t402;

    // 0x1808de10b: and edi, ebx
    *(bytes<0>*)<sym> = t403;

    // 0x1808de114: mov qword ptr [rbp - 0xb8], rax
    *(uint8_t*)0x7fff001fed7f = t404;
    *(uint8_t*)0x7fff001fed7e = t405;
    *(uint8_t*)0x7fff001fed7d = t406;
    *(uint8_t*)0x7fff001fed7c = t407;
    *(uint8_t*)0x7fff001fed7b = t408;
    *(uint8_t*)0x7fff001fed7a = t409;
    *(uint8_t*)0x7fff001fed79 = t410;
    *(uint64_t*)0x7fff001fed78 = v3439;

    // 0x1808de11b: cmp edi, esi
    *(bytes<0>*)<sym> = t411;

    // 0x1808de123: mov qword ptr [rbp - 0x110], rsi
    *(uint8_t*)0x7fff001fed27 = 0x3b;
    *(uint8_t*)0x7fff001fed26 = 0x2a;
    *(uint8_t*)0x7fff001fed25 = 0x89;
    *(uint8_t*)0x7fff001fed24 = 0xae;
    *(uint8_t*)0x7fff001fed23 = 0x9a;
    *(uint8_t*)0x7fff001fed22 = 0x94;
    *(uint8_t*)0x7fff001fed21 = 0x63;
    *(uint64_t*)0x7fff001fed20 = v3473;

    // 0x1808de12f: mov qword ptr [rbp - 0x68], rsi
    *(uint8_t*)0x7fff001fedcf = t412;
    *(uint8_t*)0x7fff001fedce = t413;
    *(uint8_t*)0x7fff001fedcd = t414;
    *(uint8_t*)0x7fff001fedcc = t415;
    *(uint8_t*)0x7fff001fedcb = t416;
    *(uint8_t*)0x7fff001fedca = t417;
    *(uint8_t*)0x7fff001fedc9 = t418;
    *(uint64_t*)0x7fff001fedc8 = v3486;

    // 0x1808de138: mov qword ptr [rbp - 0x70], rsi
    *(uint8_t*)0x7fff001fedc7 = t419;
    *(uint8_t*)0x7fff001fedc6 = t420;
    *(uint8_t*)0x7fff001fedc5 = t421;
    *(uint8_t*)0x7fff001fedc4 = t422;
    *(uint8_t*)0x7fff001fedc3 = t423;
    *(uint8_t*)0x7fff001fedc2 = t424;
    *(uint8_t*)0x7fff001fedc1 = t425;
    *(uint64_t*)0x7fff001fedc0 = v3499;

    // 0x1808de141: mov qword ptr [rbp - 0x118], rsi
    *(uint8_t*)0x7fff001fed1f = 0x0;
    *(uint8_t*)0x7fff001fed1e = 0x0;
    *(uint8_t*)0x7fff001fed1d = 0x0;
    *(uint8_t*)0x7fff001fed1c = 0x1;
    *(uint8_t*)0x7fff001fed1b = 0x7f;
    *(uint8_t*)0x7fff001fed1a = 0xff;
    *(uint8_t*)0x7fff001fed19 = 0xb6;
    *(uint64_t*)0x7fff001fed18 = v3512;

    // 0x1808de14d: mov qword ptr [rbp - 0x78], rsi
    *(uint8_t*)0x7fff001fedbf = t426;
    *(uint8_t*)0x7fff001fedbe = t427;
    *(uint8_t*)0x7fff001fedbd = t428;
    *(uint8_t*)0x7fff001fedbc = t429;
    *(uint8_t*)0x7fff001fedbb = t430;
    *(uint8_t*)0x7fff001fedba = t431;
    *(uint8_t*)0x7fff001fedb9 = t432;
    *(uint64_t*)0x7fff001fedb8 = v3525;

    // 0x1808de159: mov qword ptr [rbp - 0x180], rsi
    *(uint8_t*)0x7fff001fecb7 = t433;
    *(uint8_t*)0x7fff001fecb6 = t434;
    *(uint8_t*)0x7fff001fecb5 = t435;
    *(uint8_t*)0x7fff001fecb4 = t436;
    *(uint8_t*)0x7fff001fecb3 = t437;
    *(uint8_t*)0x7fff001fecb2 = t438;
    *(uint8_t*)0x7fff001fecb1 = t439;
    *(uint64_t*)0x7fff001fecb0 = v3538;

    // 0x1808de168: mov qword ptr [rbp - 0x58], rsi
    *(uint8_t*)0x7fff001feddf = t440;
    *(uint8_t*)0x7fff001fedde = t441;
    *(uint8_t*)0x7fff001feddd = t442;
    *(uint8_t*)0x7fff001feddc = t443;
    *(uint8_t*)0x7fff001feddb = t444;
    *(uint8_t*)0x7fff001fedda = t445;
    *(uint8_t*)0x7fff001fedd9 = t446;
    *(uint64_t*)0x7fff001fedd8 = v3551;

    // 0x1808de174: mov qword ptr [rbp - 0x28], rsi
    *(uint8_t*)0x7fff001fee0f = t447;
    *(uint8_t*)0x7fff001fee0e = t448;
    *(uint8_t*)0x7fff001fee0d = t449;
    *(uint8_t*)0x7fff001fee0c = t450;
    *(uint8_t*)0x7fff001fee0b = t451;
    *(uint8_t*)0x7fff001fee0a = t452;
    *(uint8_t*)0x7fff001fee09 = t453;
    *(uint64_t*)0x7fff001fee08 = v3564;

    // 0x1808de180: mov qword ptr [rbp - 0x90], rsi
    *(uint8_t*)0x7fff001feda7 = 0x0;
    *(uint8_t*)0x7fff001feda6 = 0x0;
    *(uint8_t*)0x7fff001feda5 = 0x7f;
    *(uint8_t*)0x7fff001feda4 = 0xff;
    *(uint8_t*)0x7fff001feda3 = 0x0;
    *(uint8_t*)0x7fff001feda2 = 0x1f;
    *(uint8_t*)0x7fff001feda1 = 0xf0;
    *(uint64_t*)0x7fff001feda0 = v3577;

    // 0x1808de18f: mov qword ptr [rbp - 0x188], rsi
    *(uint8_t*)0x7fff001fecaf = t454;
    *(uint8_t*)0x7fff001fecae = t455;
    *(uint8_t*)0x7fff001fecad = t456;
    *(uint8_t*)0x7fff001fecac = t457;
    *(uint8_t*)0x7fff001fecab = t458;
    *(uint8_t*)0x7fff001fecaa = t459;
    *(uint8_t*)0x7fff001feca9 = t460;
    *(uint64_t*)0x7fff001feca8 = v3590;

    // 0x1808de19e: mov qword ptr [rbp - 0xa8], rsi
    *(uint8_t*)0x7fff001fed8f = t461;
    *(uint8_t*)0x7fff001fed8e = t462;
    *(uint8_t*)0x7fff001fed8d = t463;
    *(uint8_t*)0x7fff001fed8c = t464;
    *(uint8_t*)0x7fff001fed8b = t465;
    *(uint8_t*)0x7fff001fed8a = t466;
    *(uint8_t*)0x7fff001fed89 = t467;
    *(uint64_t*)0x7fff001fed88 = v3603;

    // 0x1808de1ad: mov qword ptr [rbp - 0x1a0], rsi
    *(uint8_t*)0x7fff001fec97 = 0x0;
    *(uint8_t*)0x7fff001fec96 = 0x0;
    *(uint8_t*)0x7fff001fec95 = 0x0;
    *(uint8_t*)0x7fff001fec94 = 0x0;
    *(uint8_t*)0x7fff001fec93 = 0x0;
    *(uint8_t*)0x7fff001fec92 = 0x0;
    *(uint8_t*)0x7fff001fec91 = 0x0;
    *(uint64_t*)0x7fff001fec90 = v3616;

    // 0x1808de1bc: mov qword ptr [rbp - 0x198], rsi
    *(uint8_t*)0x7fff001fec9f = 0x0;
    *(uint8_t*)0x7fff001fec9e = 0x0;
    *(uint8_t*)0x7fff001fec9d = 0x0;
    *(uint8_t*)0x7fff001fec9c = 0x0;
    *(uint8_t*)0x7fff001fec9b = 0x0;
    *(uint8_t*)0x7fff001fec9a = 0x0;
    *(uint8_t*)0x7fff001fec99 = 0x0;
    *(uint64_t*)0x7fff001fec98 = v3629;

    // 0x1808de1d1: mov qword ptr [rbp - 0xf0], rdx
    *(uint8_t*)0x7fff001fed47 = 0x0;
    *(uint8_t*)0x7fff001fed46 = 0x0;
    *(uint8_t*)0x7fff001fed45 = 0x0;
    *(uint8_t*)0x7fff001fed44 = 0x0;
    *(uint8_t*)0x7fff001fed43 = 0x0;
    *(uint8_t*)0x7fff001fed42 = 0x0;
    *(uint8_t*)0x7fff001fed41 = 0x0;
    *(uint64_t*)0x7fff001fed40 = v3644;

    // 0x1808de1d8: movzx eax, al
    *(bytes<0>*)<sym> = t468;
    *(bytes<0>*)<sym> = t469;

    // 0x1808de207: mov qword ptr [rbp - 0xb0], r14
    *(uint8_t*)0x7fff001fed87 = t470;
    *(uint8_t*)0x7fff001fed86 = t471;
    *(uint8_t*)0x7fff001fed85 = t472;
    *(uint8_t*)0x7fff001fed84 = t473;
    *(uint8_t*)0x7fff001fed83 = t474;
    *(uint8_t*)0x7fff001fed82 = t475;
    *(uint8_t*)0x7fff001fed81 = t476;
    *(uint64_t*)0x7fff001fed80 = v2792;

    // 0x1808de20e: lea r9d, [r15 + r14]
    *(bytes<0>*)<sym> = t388;

    // 0x1808de215: and r14d, eax
    *(bytes<0>*)<sym> = t477;

    // 0x1808de218: lea r13d, [r15 + rcx]
    *(bytes<0>*)<sym> = t478;

    // 0x1808de21c: add r13d, 0x5f
    *(bytes<0>*)<sym> = t479;

    // 0x1808de220: and r13d, eax
    *(bytes<0>*)<sym> = t480;

    // 0x1808de232: cmp esi, r14d
    *(bytes<0>*)<sym> = t481;

    // 0x1808de239: lea ebx, [r8 + r11]
    *(bytes<0>*)<sym> = t482;

    // 0x1808de241: mov qword ptr [rbp - 0x190], r12
    *(uint8_t*)0x7fff001feca7 = 0x0;
    *(uint8_t*)0x7fff001feca6 = 0x0;
    *(uint8_t*)0x7fff001feca5 = 0x7f;
    *(uint8_t*)0x7fff001feca4 = 0xff;
    *(uint8_t*)0x7fff001feca3 = 0x0;
    *(uint8_t*)0x7fff001feca2 = 0x1f;
    *(uint8_t*)0x7fff001feca1 = 0xee;
    *(uint64_t*)0x7fff001feca0 = v2673;

    // 0x1808de24b: and r12d, eax
    *(bytes<0>*)<sym> = t483;

    // 0x1808de254: cmp r13d, r14d
    *(bytes<0>*)<sym> = t484;

    // 0x1808de259: adc edi, r10d
    *(bytes<0>*)<sym> = t485;

    // 0x1808de275: and ecx, r11d
    *(bytes<0>*)<sym> = t486;

    // 0x1808de278: cmp edx, r12d
    *(bytes<0>*)<sym> = t487;

    // 0x1808de27e: test ebx, 0x3fffffff
    *(bytes<0>*)<sym> = t483;

    // 0x1808de28d: cmp ecx, r12d
    *(bytes<0>*)<sym> = t488;

    // 0x1808de290: mov eax, r8d
    *(bytes<0>*)<sym> = t489;

    // 0x1808de296: movzx eax, al
    *(bytes<0>*)<sym> = t490;
    *(bytes<0>*)<sym> = t491;

    // 0x1808de2ce: add r15d, ecx
    *(bytes<0>*)<sym> = t492;

    // 0x1808de2d1: add r15d, 0xdc
    *(bytes<0>*)<sym> = t493;

    // 0x1808de2ef: mov qword ptr [rbp - 0xa0], rax
    *(uint8_t*)0x7fff001fed97 = 0x0;
    *(uint8_t*)0x7fff001fed96 = 0x0;
    *(uint8_t*)0x7fff001fed95 = 0x0;
    *(uint8_t*)0x7fff001fed94 = 0x0;
    *(uint8_t*)0x7fff001fed93 = 0x0;
    *(uint8_t*)0x7fff001fed92 = 0x0;
    *(uint8_t*)0x7fff001fed91 = 0x0;
    *(uint64_t*)0x7fff001fed90 = v4018;

    // 0x1808de2fe: and r15d, edx
    *(bytes<0>*)<sym> = t494;

    // 0x1808de301: cmp r15d, r14d
    *(bytes<0>*)<sym> = t495;

    // 0x1808de304: adc r10d, ebx
    *(bytes<0>*)<sym> = t496;

    // 0x1808de311: and ecx, edx
    *(bytes<0>*)<sym> = t497;

    // 0x1808de313: cmp ecx, r12d
    *(bytes<0>*)<sym> = t498;

    // 0x1808de316: mov ecx, r8d
    *(bytes<0>*)<sym> = t489;

    // 0x1808de31c: movzx ecx, cl
    *(bytes<0>*)<sym> = t499;
    *(bytes<0>*)<sym> = t500;

    // 0x1808de350: add r9d, eax
    *(bytes<0>*)<sym> = t501;

    // 0x1808de353: and r9d, edx
    *(bytes<0>*)<sym> = t502;

    // 0x1808de358: cmp r9d, eax
    *(bytes<0>*)<sym> = t503;

    // 0x1808de35e: add esi, ecx
    *(bytes<0>*)<sym> = t504;

    // 0x1808de36a: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t505;

    // 0x1808de37b: movzx eax, cl
    *(bytes<0>*)<sym> = t506;
    *(bytes<0>*)<sym> = t507;

    // 0x1808de3c5: cmp eax, 1
    *(bytes<0>*)<sym> = 0xffffffff;

    // 0x1808de3cc: cmp edx, eax
    *(bytes<0>*)<sym> = 0x148;

    // 0x1808de4dc: mov dword ptr [rbp - 0x18], esi
    *(uint32_t*)0x7fff001fee18 = 0x1;

    // 0x1808de4e7: mov byte ptr [rbp - 2], r11b
    *(uint8_t*)0x7fff001fee2e = 0x1;

    // 0x1808de516: lea edi, [rsi + r11]
    *(bytes<0>*)<sym> = t508;

    // 0x1808de51d: and r8d, ebx
    *(bytes<0>*)<sym> = t509;

    // 0x1808de526: add edi, r9d
    *(bytes<0>*)<sym> = t510;

    // 0x1808de529: and edi, ebx
    *(bytes<0>*)<sym> = t511;

    // 0x1808de533: mov qword ptr [rbp - 0xf8], rsi
    *(uint8_t*)0x7fff001fed3f = 0x0;
    *(uint8_t*)0x7fff001fed3e = 0x0;
    *(uint8_t*)0x7fff001fed3d = 0x0;
    *(uint8_t*)0x7fff001fed3c = 0x0;
    *(uint8_t*)0x7fff001fed3b = 0x0;
    *(uint8_t*)0x7fff001fed3a = 0x0;
    *(uint8_t*)0x7fff001fed39 = 0x0;
    *(uint64_t*)0x7fff001fed38 = v4782;

    // 0x1808de53f: cmp eax, r8d
    *(bytes<0>*)<sym> = t512;

    // 0x1808de54c: lea r8d, [rdx + rax]
    *(bytes<0>*)<sym> = t513;

    // 0x1808de557: and r14d, r15d
    *(bytes<0>*)<sym> = t514;

    // 0x1808de55c: cmp edi, r9d
    *(bytes<0>*)<sym> = t515;

    // 0x1808de562: lea r9d, [rax + r10]
    *(bytes<0>*)<sym> = t516;

    // 0x1808de570: cmp ebx, r14d
    *(bytes<0>*)<sym> = t517;

    // 0x1808de576: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t514;

    // 0x1808de58c: test r9d, 0x3fffffff
    *(bytes<0>*)<sym> = t518;

    // 0x1808de59a: movzx eax, al
    *(bytes<0>*)<sym> = t519;
    *(bytes<0>*)<sym> = t520;

    // 0x1808de5d3: lea ecx, [rsi + r11]
    *(bytes<0>*)<sym> = t508;

    // 0x1808de5d7: add ecx, 0x70
    *(bytes<0>*)<sym> = t521;

    // 0x1808de5df: and ecx, eax
    *(bytes<0>*)<sym> = t522;

    // 0x1808de5e3: cmp ecx, 0x70
    *(bytes<0>*)<sym> = t523;

    // 0x1808de5e9: add r10d, eax
    *(bytes<0>*)<sym> = t524;

    // 0x1808de5f6: test r10d, 0x3fffffff
    *(bytes<0>*)<sym> = t525;

    // 0x1808de606: movzx eax, al
    *(bytes<0>*)<sym> = t526;
    *(bytes<0>*)<sym> = t527;

    // 0x1808de627: mov qword ptr [rbp - 0x48], rax
    *(uint64_t*)0x7fff001fede8 = v5186;

    // 0x1808de631: mov byte ptr [rbp - 3], dil
    *(uint8_t*)0x7fff001fee2d = 0x1;

    // 0x1808de6ce: mov eax, r9d
    *(bytes<0>*)<sym> = t528;

    // 0x1808de6d6: and eax, ecx
    *(bytes<0>*)<sym> = t529;

    // 0x1808de6d8: lea r12d, [r9 + 8]
    *(bytes<0>*)<sym> = t530;

    // 0x1808de6dc: and r12d, ecx
    *(bytes<0>*)<sym> = t531;

    // 0x1808de6ef: mov r9d, r8d
    *(bytes<0>*)<sym> = t532;

    // 0x1808de6f2: and r9d, r13d
    *(bytes<0>*)<sym> = t533;

    // 0x1808de6f5: cmp r12d, eax
    *(bytes<0>*)<sym> = t534;

    // 0x1808de6f8: adc r8d, 0
    *(bytes<0>*)<sym> = t535;

    // 0x1808de706: and eax, r13d
    *(bytes<0>*)<sym> = t536;

    // 0x1808de70d: cmp eax, r9d
    *(bytes<0>*)<sym> = t537;

    // 0x1808de716: movdqu xmmword ptr [r15 + r11], xmm0
    *(uint8_t*)0x7fff001fed5f = 0x0;
    *(uint8_t*)0x7fff001fed5e = 0x0;
    *(uint8_t*)0x7fff001fed5d = 0x0;
    *(uint8_t*)0x7fff001fed5c = 0x0;
    *(uint8_t*)0x7fff001fed5b = 0x0;
    *(uint8_t*)0x7fff001fed5a = 0x0;
    *(uint8_t*)0x7fff001fed59 = 0x0;
    *(uint8_t*)0x7fff001fed58 = 0x0;
    *(uint8_t*)0x7fff001fed57 = 0x0;
    *(uint8_t*)0x7fff001fed56 = 0x0;
    *(uint8_t*)0x7fff001fed55 = 0x0;
    *(uint8_t*)0x7fff001fed54 = 0x0;
    *(uint8_t*)0x7fff001fed53 = 0x0;
    *(uint8_t*)0x7fff001fed52 = 0x0;
    *(uint8_t*)0x7fff001fed51 = 0x0;
    *(uint128_t*)0x7fff001fed50 = 0x0;

    // 0x1808de71f: movzx eax, cl
    *(bytes<0>*)<sym> = t538;
    *(bytes<0>*)<sym> = t539;

    // 0x1808de768: mov qword ptr [rbp - 0x148], rdi
    *(uint8_t*)0x7fff001fecef = t540;
    *(uint8_t*)0x7fff001fecee = t541;
    *(uint8_t*)0x7fff001feced = t542;
    *(uint8_t*)0x7fff001fecec = t543;
    *(uint8_t*)0x7fff001feceb = t544;
    *(uint8_t*)0x7fff001fecea = t545;
    *(uint8_t*)0x7fff001fece9 = t546;
    *(uint64_t*)0x7fff001fece8 = v5607;

    // 0x1808de7b6: mov qword ptr [rbp - 0x160], rcx
    *(uint8_t*)0x7fff001fecd7 = 0x57;
    *(uint8_t*)0x7fff001fecd6 = 0x7a;
    *(uint8_t*)0x7fff001fecd5 = 0x8d;
    *(uint8_t*)0x7fff001fecd4 = 0x7;
    *(uint8_t*)0x7fff001fecd3 = 0x96;
    *(uint8_t*)0x7fff001fecd2 = 0xf7;
    *(uint8_t*)0x7fff001fecd1 = 0x9;
    *(uint64_t*)0x7fff001fecd0 = v5701;

    // 0x1808de81a: mov qword ptr [rbp - 0x178], rdx
    *(uint8_t*)0x7fff001fecbf = 0x86;
    *(uint8_t*)0x7fff001fecbe = 0xc9;
    *(uint8_t*)0x7fff001fecbd = 0xbc;
    *(uint8_t*)0x7fff001fecbc = 0x62;
    *(uint8_t*)0x7fff001fecbb = 0x41;
    *(uint8_t*)0x7fff001fecba = 0xc7;
    *(uint8_t*)0x7fff001fecb9 = 0xe4;
    *(uint64_t*)0x7fff001fecb8 = v5829;

    // 0x1808de929: cmp r11, rcx
    *(bytes<0>*)<sym> = 0x83b630aaccbb2ca9;

    // 0x1808de939: mov qword ptr [rbp - 0x20], rcx
    *(uint64_t*)0x7fff001fee10 = v6155;

    // 0x1808de9f8: mov qword ptr [rbp - 0x170], rdi
    *(uint8_t*)0x7fff001fecc7 = 0x0;
    *(uint8_t*)0x7fff001fecc6 = 0x0;
    *(uint8_t*)0x7fff001fecc5 = 0x0;
    *(uint8_t*)0x7fff001fecc4 = 0x0;
    *(uint8_t*)0x7fff001fecc3 = 0x0;
    *(uint8_t*)0x7fff001fecc2 = 0x0;
    *(uint8_t*)0x7fff001fecc1 = 0x0;
    *(uint64_t*)0x7fff001fecc0 = v6382;

    // 0x1808dea05: mov qword ptr [rbp - 0x100], rsi
    *(uint8_t*)0x7fff001fed37 = 0x0;
    *(uint8_t*)0x7fff001fed36 = 0x0;
    *(uint8_t*)0x7fff001fed35 = 0x0;
    *(uint8_t*)0x7fff001fed34 = 0x0;
    *(uint8_t*)0x7fff001fed33 = 0x0;
    *(uint8_t*)0x7fff001fed32 = 0x0;
    *(uint8_t*)0x7fff001fed31 = 0x0;
    *(uint64_t*)0x7fff001fed30 = v6402;

    // 0x1808dea12: mov qword ptr [rbp - 0x10], rcx
    *(uint64_t*)0x7fff001fee20 = v6417;

    // 0x1808dea30: mov qword ptr [rbp - 0x48], rcx
    *(uint8_t*)0x7fff001fedef = 0x0;
    *(uint8_t*)0x7fff001fedee = 0x0;
    *(uint8_t*)0x7fff001feded = 0x0;
    *(uint8_t*)0x7fff001fedec = 0x0;
    *(uint8_t*)0x7fff001fedeb = 0x0;
    *(uint8_t*)0x7fff001fedea = 0x0;
    *(uint8_t*)0x7fff001fede9 = 0x0;
    *(uint64_t*)0x7fff001fede8 = v6453;

    // 0x1808dea5b: mov qword ptr [rbp - 0x158], rsi
    *(uint8_t*)0x7fff001fecdf = 0x8c;
    *(uint8_t*)0x7fff001fecde = 0xfa;
    *(uint8_t*)0x7fff001fecdd = 0xe;
    *(uint8_t*)0x7fff001fecdc = 0x4b;
    *(uint8_t*)0x7fff001fecdb = 0x37;
    *(uint8_t*)0x7fff001fecda = 0xfa;
    *(uint8_t*)0x7fff001fecd9 = 0x3a;
    *(uint64_t*)0x7fff001fecd8 = v6503;

    // 0x1808dea68: mov qword ptr [rbp - 0x168], rcx
    *(uint8_t*)0x7fff001feccf = 0x0;
    *(uint8_t*)0x7fff001fecce = 0x0;
    *(uint8_t*)0x7fff001feccd = 0x0;
    *(uint8_t*)0x7fff001feccc = 0x0;
    *(uint8_t*)0x7fff001feccb = 0x0;
    *(uint8_t*)0x7fff001fecca = 0x0;
    *(uint8_t*)0x7fff001fecc9 = 0x0;
    *(uint64_t*)0x7fff001fecc8 = v6521;

    // 0x1808deab0: mov qword ptr [rbp - 0x150], rdi
    *(uint8_t*)0x7fff001fece7 = 0xf;
    *(uint8_t*)0x7fff001fece6 = 0xf0;
    *(uint8_t*)0x7fff001fece5 = 0xfc;
    *(uint8_t*)0x7fff001fece4 = 0xb9;
    *(uint8_t*)0x7fff001fece3 = 0xf7;
    *(uint8_t*)0x7fff001fece2 = 0x1f;
    *(uint8_t*)0x7fff001fece1 = 0x8d;
    *(uint64_t*)0x7fff001fece0 = v6605;

    // 0x1808deabc: mov dword ptr [rbp - 0xcc], ecx
    *(uint8_t*)0x7fff001fed67 = 0x0;
    *(uint8_t*)0x7fff001fed66 = 0x0;
    *(uint8_t*)0x7fff001fed65 = 0x0;
    *(uint8_t*)0x7fff001fed64 = 0x0;
    *(uint32_t*)0x7fff001fed64 = 0x0;

    // 0x1808deb07: mov qword ptr [rbp - 0x140], rdx
    *(uint8_t*)0x7fff001fecf7 = 0xd0;
    *(uint8_t*)0x7fff001fecf6 = 0x2b;
    *(uint8_t*)0x7fff001fecf5 = 0x27;
    *(uint8_t*)0x7fff001fecf4 = 0x78;
    *(uint8_t*)0x7fff001fecf3 = 0x9a;
    *(uint8_t*)0x7fff001fecf2 = 0x24;
    *(uint8_t*)0x7fff001fecf1 = 0x5a;
    *(uint64_t*)0x7fff001fecf0 = v6717;

    // 0x1808deb13: mov dword ptr [rbp - 0xc8], ecx
    *(uint8_t*)0x7fff001fed6b = 0x0;
    *(uint8_t*)0x7fff001fed6a = 0x0;
    *(uint8_t*)0x7fff001fed69 = 0x0;
    *(uint8_t*)0x7fff001fed68 = 0x0;
    *(uint32_t*)0x7fff001fed68 = 0x0;

    // 0x1808deb6d: mov qword ptr [rbp - 0xe8], rcx
    *(uint8_t*)0x7fff001fed4f = 0x0;
    *(uint8_t*)0x7fff001fed4e = 0x0;
    *(uint8_t*)0x7fff001fed4d = 0x0;
    *(uint8_t*)0x7fff001fed4c = 0x0;
    *(uint8_t*)0x7fff001fed4b = 0x0;
    *(uint8_t*)0x7fff001fed4a = 0x0;
    *(uint8_t*)0x7fff001fed49 = 0x0;
    *(uint64_t*)0x7fff001fed48 = v6848;

    // 0x1808deb92: mov dword ptr [rbp - 0xc4], edx
    *(uint8_t*)0x7fff001fed6f = 0x0;
    *(uint8_t*)0x7fff001fed6e = 0x0;
    *(uint8_t*)0x7fff001fed6d = 0x0;
    *(uint8_t*)0x7fff001fed6c = 0x1;
    *(uint32_t*)0x7fff001fed6c = 0x1;

    // 0x1808deba5: mov qword ptr [rbp - 0x18], rcx
    *(uint8_t*)0x7fff001fee1f = 0x0;
    *(uint8_t*)0x7fff001fee1e = 0x0;
    *(uint8_t*)0x7fff001fee1d = 0x0;
    *(uint8_t*)0x7fff001fee1c = 0x0;
    *(uint8_t*)0x7fff001fee1b = 0x0;
    *(uint8_t*)0x7fff001fee1a = 0x0;
    *(uint8_t*)0x7fff001fee19 = 0x0;
    *(uint64_t*)0x7fff001fee18 = v6917;

    // 0x1808debac: mov qword ptr [rbp - 0x38], rax
    *(uint8_t*)0x7fff001fedff = 0x39;
    *(uint8_t*)0x7fff001fedfe = 0x12;
    *(uint8_t*)0x7fff001fedfd = 0xc5;
    *(uint8_t*)0x7fff001fedfc = 0x3c;
    *(uint8_t*)0x7fff001fedfb = 0xc0;
    *(uint8_t*)0x7fff001fedfa = 0x39;
    *(uint8_t*)0x7fff001fedf9 = 0xe0;
    *(uint64_t*)0x7fff001fedf8 = v6939;

    // 0x1808debb9: mov qword ptr [rbp - 0x138], rax
    *(uint8_t*)0x7fff001fecff = 0x0;
    *(uint8_t*)0x7fff001fecfe = 0x0;
    *(uint8_t*)0x7fff001fecfd = 0x0;
    *(uint8_t*)0x7fff001fecfc = 0x0;
    *(uint8_t*)0x7fff001fecfb = 0x0;
    *(uint8_t*)0x7fff001fecfa = 0x0;
    *(uint8_t*)0x7fff001fecf9 = 0x0;
    *(uint64_t*)0x7fff001fecf8 = v6967;

    // 0x1808debc6: mov qword ptr [rbp - 0x60], rcx
    *(uint8_t*)0x7fff001fedd7 = 0x0;
    *(uint8_t*)0x7fff001fedd6 = 0x0;
    *(uint8_t*)0x7fff001fedd5 = 0x0;
    *(uint8_t*)0x7fff001fedd4 = 0x0;
    *(uint8_t*)0x7fff001fedd3 = 0x0;
    *(uint8_t*)0x7fff001fedd2 = 0x0;
    *(uint8_t*)0x7fff001fedd1 = 0x0;
    *(uint64_t*)0x7fff001fedd0 = v6987;

    // 0x1808debed: mov qword ptr [rbp - 0x68], rdx
    *(uint8_t*)0x7fff001fedcf = t547;
    *(uint8_t*)0x7fff001fedce = t548;
    *(uint8_t*)0x7fff001fedcd = t549;
    *(uint8_t*)0x7fff001fedcc = t550;
    *(uint8_t*)0x7fff001fedcb = t551;
    *(uint8_t*)0x7fff001fedca = t552;
    *(uint8_t*)0x7fff001fedc9 = t553;
    *(uint64_t*)0x7fff001fedc8 = v7028;

    // 0x1808dec11: mov qword ptr [rbp - 0x70], rax
    *(uint8_t*)0x7fff001fedc7 = t554;
    *(uint8_t*)0x7fff001fedc6 = t555;
    *(uint8_t*)0x7fff001fedc5 = t556;
    *(uint8_t*)0x7fff001fedc4 = t557;
    *(uint8_t*)0x7fff001fedc3 = t558;
    *(uint8_t*)0x7fff001fedc2 = t559;
    *(uint8_t*)0x7fff001fedc1 = t560;
    *(uint64_t*)0x7fff001fedc0 = v7059;

    // 0x1808dec46: mov ecx, edi
    *(bytes<0>*)<sym> = t561;

    // 0x1808dec48: and ecx, eax
    *(bytes<0>*)<sym> = t562;

    // 0x1808dec4a: add ecx, ecx
    *(bytes<0>*)<sym> = t563;

    // 0x1808dec4c: lea ebx, [rdi + rax]
    *(bytes<0>*)<sym> = t564;

    // 0x1808dec54: and ebx, edx
    *(bytes<0>*)<sym> = t565;

    // 0x1808dec56: neg ecx
    *(bytes<0>*)<sym> = t566;

    // 0x1808dec58: lea r13d, [rdi + rcx]
    *(bytes<0>*)<sym> = t567;

    // 0x1808dec5c: add r13d, 0x82d30ee
    *(bytes<0>*)<sym> = t568;

    // 0x1808dec63: and r13d, edx
    *(bytes<0>*)<sym> = t569;

    // 0x1808dec77: and esi, 0x23a5d60c
    *(bytes<0>*)<sym> = t570;

    // 0x1808dec7f: cmp ebx, eax
    *(bytes<0>*)<sym> = t571;

    // 0x1808dec86: cmp r13d, ebx
    *(bytes<0>*)<sym> = t572;

    // 0x1808dec8d: add r8d, ecx
    *(bytes<0>*)<sym> = t573;

    // 0x1808dec96: lea eax, [r8 + r9]
    *(bytes<0>*)<sym> = t574;

    // 0x1808dec9c: sub eax, esi
    *(bytes<0>*)<sym> = t575;

    // 0x1808dec9e: sub eax, edi
    *(bytes<0>*)<sym> = t576;

    // 0x1808decaa: and ebx, edx
    *(bytes<0>*)<sym> = t577;

    // 0x1808decac: and r11d, edx
    *(bytes<0>*)<sym> = t578;

    // 0x1808decbc: cmp ebx, r9d
    *(bytes<0>*)<sym> = t579;

    // 0x1808decc3: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t580;

    // 0x1808decd4: or esi, edi
    *(bytes<0>*)<sym> = t581;

    // 0x1808decd6: neg esi
    *(bytes<0>*)<sym> = t582;

    // 0x1808decd8: test esi, 0x3fffffff
    *(bytes<0>*)<sym> = t583;

    // 0x1808dece5: cmp r11d, ebx
    *(bytes<0>*)<sym> = t584;

    // 0x1808decfd: mov qword ptr [rbp - 0x88], rdx
    *(uint8_t*)0x7fff001fedaf = 0x0;
    *(uint8_t*)0x7fff001fedae = 0x0;
    *(uint8_t*)0x7fff001fedad = 0x0;
    *(uint8_t*)0x7fff001fedac = 0x0;
    *(uint8_t*)0x7fff001fedab = 0x0;
    *(uint8_t*)0x7fff001fedaa = 0x0;
    *(uint8_t*)0x7fff001feda9 = 0x0;
    *(uint64_t*)0x7fff001feda8 = v7410;

    // 0x1808ded14: movzx eax, cl
    *(bytes<0>*)<sym> = t585;
    *(bytes<0>*)<sym> = t586;

    // 0x1808ded2b: mov qword ptr [rbp - 0x78], r13
    *(uint8_t*)0x7fff001fedbf = t587;
    *(uint8_t*)0x7fff001fedbe = t588;
    *(uint8_t*)0x7fff001fedbd = t589;
    *(uint8_t*)0x7fff001fedbc = t590;
    *(uint8_t*)0x7fff001fedbb = t591;
    *(uint8_t*)0x7fff001fedba = t592;
    *(uint8_t*)0x7fff001fedb9 = t593;
    *(uint64_t*)0x7fff001fedb8 = v7483;

    // 0x1808dedcf: mov qword ptr [rbp - 0x80], r9
    *(uint8_t*)0x7fff001fedb7 = t594;
    *(uint8_t*)0x7fff001fedb6 = t595;
    *(uint8_t*)0x7fff001fedb5 = t596;
    *(uint8_t*)0x7fff001fedb4 = t597;
    *(uint8_t*)0x7fff001fedb3 = t598;
    *(uint8_t*)0x7fff001fedb2 = t599;
    *(uint8_t*)0x7fff001fedb1 = t600;
    *(uint64_t*)0x7fff001fedb0 = v7680;

    // 0x1808dee4b: and r8d, edi
    *(bytes<0>*)<sym> = t601;

    // 0x1808dee69: cmp rsi, rdi
    *(bytes<0>*)<sym> = t602;

    // 0x1808dee6c: adc ecx, r9d
    *(bytes<0>*)<sym> = t603;

    // 0x1808dee72: cmp rsi, rdx
    *(bytes<0>*)<sym> = t604;

    // 0x1808dee75: sbb ecx, r8d
    *(bytes<0>*)<sym> = t605;

    // 0x1808dee8c: mov qword ptr [rsi + rax], r15
    *(uint8_t*)0x7fff001fed07 = t606;
    *(uint8_t*)0x7fff001fed06 = t607;
    *(uint8_t*)0x7fff001fed05 = t608;
    *(uint8_t*)0x7fff001fed04 = t609;
    *(uint8_t*)0x7fff001fed03 = t610;
    *(uint8_t*)0x7fff001fed02 = t611;
    *(uint8_t*)0x7fff001fed01 = t612;
    *(uint64_t*)0x7fff001fed00 = v7501;

    // 0x1808def4b: mov qword ptr [rbp - 0x40], rax
    *(uint8_t*)0x7fff001fedf7 = t613;
    *(uint8_t*)0x7fff001fedf6 = t614;
    *(uint8_t*)0x7fff001fedf5 = t615;
    *(uint8_t*)0x7fff001fedf4 = t616;
    *(uint8_t*)0x7fff001fedf3 = t617;
    *(uint8_t*)0x7fff001fedf2 = t618;
    *(uint8_t*)0x7fff001fedf1 = t619;
    *(uint64_t*)0x7fff001fedf0 = v8166;

    // 0x1808def98: mov qword ptr [rbp - 0x20], rcx
    *(uint8_t*)0x7fff001fee17 = 0x0;
    *(uint8_t*)0x7fff001fee16 = 0x0;
    *(uint8_t*)0x7fff001fee15 = 0x0;
    *(uint8_t*)0x7fff001fee14 = 0x0;
    *(uint8_t*)0x7fff001fee13 = 0x0;
    *(uint8_t*)0x7fff001fee12 = 0x0;
    *(uint8_t*)0x7fff001fee11 = 0x0;
    *(uint64_t*)0x7fff001fee10 = v8231;

    // 0x1808defb5: mov qword ptr [rbp - 0x28], r9
    *(uint8_t*)0x7fff001fee0f = t620;
    *(uint8_t*)0x7fff001fee0e = t621;
    *(uint8_t*)0x7fff001fee0d = t622;
    *(uint8_t*)0x7fff001fee0c = t623;
    *(uint8_t*)0x7fff001fee0b = t624;
    *(uint8_t*)0x7fff001fee0a = t625;
    *(uint8_t*)0x7fff001fee09 = t626;
    *(uint64_t*)0x7fff001fee08 = v8280;

    // 0x1808df018: cmp rax, r10
    *(bytes<0>*)<sym> = t627;

    // 0x1808df01b: adc ecx, r11d
    *(bytes<0>*)<sym> = t628;

    // 0x1808df033: mov qword ptr [r10 + r11], rbx
    *(uint8_t*)0x7fff001fed07 = t629;
    *(uint8_t*)0x7fff001fed06 = t630;
    *(uint8_t*)0x7fff001fed05 = t631;
    *(uint8_t*)0x7fff001fed04 = t632;
    *(uint8_t*)0x7fff001fed03 = t633;
    *(uint8_t*)0x7fff001fed02 = t634;
    *(uint8_t*)0x7fff001fed01 = t635;
    *(uint64_t*)0x7fff001fed00 = v8389;

    // 0x1808df0d6: mov qword ptr [rbp - 0xc0], rax
    *(uint8_t*)0x7fff001fed77 = t636;
    *(uint8_t*)0x7fff001fed76 = t637;
    *(uint8_t*)0x7fff001fed75 = t638;
    *(uint8_t*)0x7fff001fed74 = t639;
    *(uint8_t*)0x7fff001fed73 = t640;
    *(uint8_t*)0x7fff001fed72 = t641;
    *(uint8_t*)0x7fff001fed71 = t642;
    *(uint64_t*)0x7fff001fed70 = v8581;

    // 0x1808df0f5: mov qword ptr [rbp - 0x58], rcx
    *(uint8_t*)0x7fff001feddf = t643;
    *(uint8_t*)0x7fff001fedde = t644;
    *(uint8_t*)0x7fff001feddd = t645;
    *(uint8_t*)0x7fff001feddc = t646;
    *(uint8_t*)0x7fff001feddb = t647;
    *(uint8_t*)0x7fff001fedda = t648;
    *(uint8_t*)0x7fff001fedd9 = t649;
    *(uint64_t*)0x7fff001fedd8 = v8615;

    // 0x1808df109: lea ecx, [r9 + rsi]
    *(bytes<0>*)<sym> = t650;

    // 0x1808df114: mov qword ptr [rbp - 0x10], rdi
    *(uint8_t*)0x7fff001fee27 = 0x0;
    *(uint8_t*)0x7fff001fee26 = 0x0;
    *(uint8_t*)0x7fff001fee25 = 0x0;
    *(uint8_t*)0x7fff001fee24 = 0x0;
    *(uint8_t*)0x7fff001fee23 = 0x0;
    *(uint8_t*)0x7fff001fee22 = 0x0;
    *(uint8_t*)0x7fff001fee21 = 0x0;
    *(uint64_t*)0x7fff001fee20 = v8663;

    // 0x1808df123: and ecx, eax
    *(bytes<0>*)<sym> = t651;

    // 0x1808df138: cmp r8d, ecx
    *(bytes<0>*)<sym> = t652;

    // 0x1808df145: add r8d, eax
    *(bytes<0>*)<sym> = t653;

    // 0x1808df14b: and esi, r10d
    *(bytes<0>*)<sym> = t654;

    // 0x1808df160: cmp edi, esi
    *(bytes<0>*)<sym> = t655;

    // 0x1808df16d: mov qword ptr [rdi], rsi
    *(uint8_t*)0x7fff001fee47 = 0x39;
    *(uint8_t*)0x7fff001fee46 = 0x12;
    *(uint8_t*)0x7fff001fee45 = 0xc5;
    *(uint8_t*)0x7fff001fee44 = 0x3c;
    *(uint8_t*)0x7fff001fee43 = 0xc0;
    *(uint8_t*)0x7fff001fee42 = 0x39;
    *(uint8_t*)0x7fff001fee41 = 0xe0;
    *(uint64_t*)0x7fff001fee40 = v8800;

    // 0x1808df174: mov qword ptr [rdi + 8], rsi
    *(uint8_t*)0x7fff001fee4f = t656;
    *(uint8_t*)0x7fff001fee4e = t657;
    *(uint8_t*)0x7fff001fee4d = t658;
    *(uint8_t*)0x7fff001fee4c = t659;
    *(uint8_t*)0x7fff001fee4b = t660;
    *(uint8_t*)0x7fff001fee4a = t661;
    *(uint8_t*)0x7fff001fee49 = t662;
    *(uint64_t*)0x7fff001fee48 = v8813;

    // 0x1808df17c: mov qword ptr [rdi + 0x38], rsi
    *(uint8_t*)0x7fff001fee7f = t663;
    *(uint8_t*)0x7fff001fee7e = t664;
    *(uint8_t*)0x7fff001fee7d = t665;
    *(uint8_t*)0x7fff001fee7c = t666;
    *(uint8_t*)0x7fff001fee7b = t667;
    *(uint8_t*)0x7fff001fee7a = t668;
    *(uint8_t*)0x7fff001fee79 = t669;
    *(uint64_t*)0x7fff001fee78 = v8826;

    // 0x1808df184: mov qword ptr [rdi + 0x78], rsi
    *(uint8_t*)0x7fff001feebf = t670;
    *(uint8_t*)0x7fff001feebe = t671;
    *(uint8_t*)0x7fff001feebd = t672;
    *(uint8_t*)0x7fff001feebc = t673;
    *(uint8_t*)0x7fff001feebb = t674;
    *(uint8_t*)0x7fff001feeba = t675;
    *(uint8_t*)0x7fff001feeb9 = t676;
    *(uint64_t*)0x7fff001feeb8 = v8839;

    // 0x1808df188: mov qword ptr [rdi + 0x80], r15
    *(uint8_t*)0x7fff001feec7 = t677;
    *(uint8_t*)0x7fff001feec6 = t678;
    *(uint8_t*)0x7fff001feec5 = t679;
    *(uint8_t*)0x7fff001feec4 = t680;
    *(uint8_t*)0x7fff001feec3 = t681;
    *(uint8_t*)0x7fff001feec2 = t682;
    *(uint8_t*)0x7fff001feec1 = t683;
    *(uint64_t*)0x7fff001feec0 = v8090;

    // 0x1808df193: mov qword ptr [rdi + 0xa0], rsi
    *(uint8_t*)0x7fff001feee7 = t684;
    *(uint8_t*)0x7fff001feee6 = t685;
    *(uint8_t*)0x7fff001feee5 = t686;
    *(uint8_t*)0x7fff001feee4 = t687;
    *(uint8_t*)0x7fff001feee3 = t688;
    *(uint8_t*)0x7fff001feee2 = t689;
    *(uint8_t*)0x7fff001feee1 = t690;
    *(uint64_t*)0x7fff001feee0 = v8863;

    // 0x1808df19e: mov qword ptr [rdi + 0xb8], rsi
    *(uint8_t*)0x7fff001feeff = t691;
    *(uint8_t*)0x7fff001feefe = t692;
    *(uint8_t*)0x7fff001feefd = t693;
    *(uint8_t*)0x7fff001feefc = t694;
    *(uint8_t*)0x7fff001feefb = t695;
    *(uint8_t*)0x7fff001feefa = t696;
    *(uint8_t*)0x7fff001feef9 = t697;
    *(uint64_t*)0x7fff001feef8 = v8876;

    // 0x1808df1a5: mov qword ptr [rdi + 0xf0], r13
    *(uint8_t*)0x7fff001fef37 = t698;
    *(uint8_t*)0x7fff001fef36 = t699;
    *(uint8_t*)0x7fff001fef35 = t700;
    *(uint8_t*)0x7fff001fef34 = t701;
    *(uint8_t*)0x7fff001fef33 = t702;
    *(uint8_t*)0x7fff001fef32 = t703;
    *(uint8_t*)0x7fff001fef31 = t704;
    *(uint64_t*)0x7fff001fef30 = v8477;

    // 0x1808df1ac: mov qword ptr [rdi + 0x120], r12
    *(uint8_t*)0x7fff001fef67 = t705;
    *(uint8_t*)0x7fff001fef66 = t706;
    *(uint8_t*)0x7fff001fef65 = t707;
    *(uint8_t*)0x7fff001fef64 = t708;
    *(uint8_t*)0x7fff001fef63 = t709;
    *(uint8_t*)0x7fff001fef62 = t710;
    *(uint8_t*)0x7fff001fef61 = t711;
    *(uint64_t*)0x7fff001fef60 = v8551;

    // 0x1808df1b3: mov qword ptr [rdi + 0x138], r11
    *(uint8_t*)0x7fff001fef7f = t712;
    *(uint8_t*)0x7fff001fef7e = t713;
    *(uint8_t*)0x7fff001fef7d = t714;
    *(uint8_t*)0x7fff001fef7c = t715;
    *(uint8_t*)0x7fff001fef7b = t716;
    *(uint8_t*)0x7fff001fef7a = t717;
    *(uint8_t*)0x7fff001fef79 = t718;
    *(uint64_t*)0x7fff001fef78 = v8655;

    // 0x1808df1c1: test r8d, 0x3fffffff
    *(bytes<0>*)<sym> = t719;

    // 0x1808df1e2: movzx eax, al
    *(bytes<0>*)<sym> = t720;
    *(bytes<0>*)<sym> = t721;

    // 0x1808df23f: mov qword ptr [r12 + 0x170], rax
    *(uint8_t*)0x7fff001fefb7 = t722;
    *(uint8_t*)0x7fff001fefb6 = t723;
    *(uint8_t*)0x7fff001fefb5 = t724;
    *(uint8_t*)0x7fff001fefb4 = t725;
    *(uint8_t*)0x7fff001fefb3 = t726;
    *(uint8_t*)0x7fff001fefb2 = t727;
    *(uint8_t*)0x7fff001fefb1 = t728;
    *(uint64_t*)0x7fff001fefb0 = v9090;

    // 0x1808df35a: mov qword ptr [r12 + 0x178], r14
    *(uint8_t*)0x7fff001fefbf = t729;
    *(uint8_t*)0x7fff001fefbe = t730;
    *(uint8_t*)0x7fff001fefbd = t731;
    *(uint8_t*)0x7fff001fefbc = t732;
    *(uint8_t*)0x7fff001fefbb = t733;
    *(uint8_t*)0x7fff001fefba = t734;
    *(uint8_t*)0x7fff001fefb9 = t735;
    *(uint64_t*)0x7fff001fefb8 = v9275;

    // 0x1808df362: mov qword ptr [r12 + 0x180], r8
    *(uint64_t*)0x7fff001fefc0 = v9403;

    // 0x1808df36a: mov qword ptr [r12 + 0x188], rdx
    *(uint64_t*)0x7fff001fefc8 = v9411;

    // 0x1808df397: mov qword ptr [r12 + 0x198], rcx
    *(uint64_t*)0x7fff001fefd8 = v9470;

    // 0x1808df3a9: mov qword ptr [r12 + 0x1a0], rax
    *(uint64_t*)0x7fff001fefe0 = v9489;

    // 0x1808df3be: mov qword ptr [r12 + 0x1a8], rax
    *(uint64_t*)0x7fff001fefe8 = v9504;

    // 0x1803e09fc: call 0x180390039
    *(uint8_t*)0x7fff001fee3f = 0x0;
    *(uint8_t*)0x7fff001fee3e = 0x0;
    *(uint8_t*)0x7fff001fee3d = 0x0;
    *(uint8_t*)0x7fff001fee3c = 0x1;
    *(uint8_t*)0x7fff001fee3b = 0x80;
    *(uint8_t*)0x7fff001fee3a = 0x3e;
    *(uint8_t*)0x7fff001fee39 = 0xa;
    *(uint64_t*)0x7fff001fee38 = 0x1803e0a01;

    // 0x1803e0a09: call 0x1801a2674
    *(uint8_t*)0x7fff001fefff = 0x0;
    *(uint8_t*)0x7fff001feffe = 0x0;
    *(uint8_t*)0x7fff001feffd = 0x0;
    *(uint8_t*)0x7fff001feffc = 0x1;
    *(uint8_t*)0x7fff001feffb = 0x80;
    *(uint8_t*)0x7fff001feffa = 0x3e;
    *(uint8_t*)0x7fff001feff9 = 0xa;
    *(uint64_t*)0x7fff001feff8 = 0x1803e0a0e;

    // 0x1801a2674: push r15
    *(uint8_t*)0x7fff001feff7 = t736;
    *(uint8_t*)0x7fff001feff6 = t737;
    *(uint8_t*)0x7fff001feff5 = t738;
    *(uint8_t*)0x7fff001feff4 = t739;
    *(uint8_t*)0x7fff001feff3 = t740;
    *(uint8_t*)0x7fff001feff2 = t741;
    *(uint8_t*)0x7fff001feff1 = t742;
    *(uint64_t*)0x7fff001feff0 = v9685;

    // 0x1801a2676: push r14
    *(uint8_t*)0x7fff001fefef = t743;
    *(uint8_t*)0x7fff001fefee = t744;
    *(uint8_t*)0x7fff001fefed = t745;
    *(uint8_t*)0x7fff001fefec = t746;
    *(uint8_t*)0x7fff001fefeb = t747;
    *(uint8_t*)0x7fff001fefea = t748;
    *(uint8_t*)0x7fff001fefe9 = t749;
    *(uint64_t*)0x7fff001fefe8 = v9689;

    // 0x1801a2678: push r13
    *(uint8_t*)0x7fff001fefe7 = t750;
    *(uint8_t*)0x7fff001fefe6 = t751;
    *(uint8_t*)0x7fff001fefe5 = t752;
    *(uint8_t*)0x7fff001fefe4 = t753;
    *(uint8_t*)0x7fff001fefe3 = t754;
    *(uint8_t*)0x7fff001fefe2 = t755;
    *(uint8_t*)0x7fff001fefe1 = t756;
    *(uint64_t*)0x7fff001fefe0 = v9709;

    // 0x1801a267a: push r12
    *(uint8_t*)0x7fff001fefdf = 0x0;
    *(uint8_t*)0x7fff001fefde = 0x0;
    *(uint8_t*)0x7fff001fefdd = 0x60;
    *(uint8_t*)0x7fff001fefdc = 0x0;
    *(uint8_t*)0x7fff001fefdb = 0x0;
    *(uint8_t*)0x7fff001fefda = 0x0;
    *(uint8_t*)0x7fff001fefd9 = 0x4;
    *(uint64_t*)0x7fff001fefd8 = v9699;

    // 0x1801a267c: push rsi
    *(uint8_t*)0x7fff001fefd7 = t757;
    *(uint8_t*)0x7fff001fefd6 = t758;
    *(uint8_t*)0x7fff001fefd5 = t759;
    *(uint8_t*)0x7fff001fefd4 = t760;
    *(uint8_t*)0x7fff001fefd3 = t761;
    *(uint8_t*)0x7fff001fefd2 = t762;
    *(uint8_t*)0x7fff001fefd1 = t763;
    *(uint64_t*)0x7fff001fefd0 = v9705;

    // 0x1801a267d: push rdi
    *(uint8_t*)0x7fff001fefcf = t764;
    *(uint8_t*)0x7fff001fefce = t765;
    *(uint8_t*)0x7fff001fefcd = t766;
    *(uint8_t*)0x7fff001fefcc = t767;
    *(uint8_t*)0x7fff001fefcb = t768;
    *(uint8_t*)0x7fff001fefca = t769;
    *(uint8_t*)0x7fff001fefc9 = t770;
    *(uint64_t*)0x7fff001fefc8 = v9663;

    // 0x1801a267e: push rbp
    *(uint8_t*)0x7fff001fefc7 = t771;
    *(uint8_t*)0x7fff001fefc6 = t772;
    *(uint8_t*)0x7fff001fefc5 = t773;
    *(uint8_t*)0x7fff001fefc4 = t774;
    *(uint8_t*)0x7fff001fefc3 = t775;
    *(uint8_t*)0x7fff001fefc2 = t776;
    *(uint8_t*)0x7fff001fefc1 = t777;
    *(uint64_t*)0x7fff001fefc0 = v9719;

    // 0x1801a267f: push rbx
    *(uint8_t*)0x7fff001fefbf = t778;
    *(uint8_t*)0x7fff001fefbe = t779;
    *(uint8_t*)0x7fff001fefbd = t780;
    *(uint8_t*)0x7fff001fefbc = t781;
    *(uint8_t*)0x7fff001fefbb = t782;
    *(uint8_t*)0x7fff001fefba = t783;
    *(uint8_t*)0x7fff001fefb9 = t784;
    *(uint64_t*)0x7fff001fefb8 = v9697;

    // 0x1801a26df: mov qword ptr [rcx], 0
    *(uint8_t*)0x7fff001fefaf = 0x0;
    *(uint8_t*)0x7fff001fefae = 0x0;
    *(uint8_t*)0x7fff001fefad = 0x0;
    *(uint8_t*)0x7fff001fefac = 0x0;
    *(uint8_t*)0x7fff001fefab = 0x0;
    *(uint8_t*)0x7fff001fefaa = 0x0;
    *(uint8_t*)0x7fff001fefa9 = 0x0;
    *(uint64_t*)0x7fff001fefa8 = 0x0;

    // 0x1801a26ee: mov qword ptr [r14], rax
    *(uint8_t*)0x7fff001fefb7 = t785;
    *(uint8_t*)0x7fff001fefb6 = t786;
    *(uint8_t*)0x7fff001fefb5 = t787;
    *(uint8_t*)0x7fff001fefb4 = t788;
    *(uint8_t*)0x7fff001fefb3 = t789;
    *(uint8_t*)0x7fff001fefb2 = t790;
    *(uint8_t*)0x7fff001fefb1 = t791;
    *(uint64_t*)0x7fff001fefb0 = v9847;

    // 0x1801a2734: mov qword ptr [rsp + 0x38], r9
    *(uint8_t*)0x7fff001fef5f = t792;
    *(uint8_t*)0x7fff001fef5e = t793;
    *(uint8_t*)0x7fff001fef5d = t794;
    *(uint8_t*)0x7fff001fef5c = t795;
    *(uint8_t*)0x7fff001fef5b = t796;
    *(uint8_t*)0x7fff001fef5a = t797;
    *(uint8_t*)0x7fff001fef59 = t798;
    *(uint64_t*)0x7fff001fef58 = v9968;

    // 0x1801a276c: mov qword ptr [rsp + 0x80], r10
    *(uint8_t*)0x7fff001fefa7 = t799;
    *(uint8_t*)0x7fff001fefa6 = t800;
    *(uint8_t*)0x7fff001fefa5 = t801;
    *(uint8_t*)0x7fff001fefa4 = t802;
    *(uint8_t*)0x7fff001fefa3 = t803;
    *(uint8_t*)0x7fff001fefa2 = t804;
    *(uint8_t*)0x7fff001fefa1 = t805;
    *(uint64_t*)0x7fff001fefa0 = v10019;

    // 0x1801a277a: call rax
    *(uint8_t*)0x7fff001fef1f = 0x0;
    *(uint8_t*)0x7fff001fef1e = 0x0;
    *(uint8_t*)0x7fff001fef1d = 0x0;
    *(uint8_t*)0x7fff001fef1c = 0x1;
    *(uint8_t*)0x7fff001fef1b = 0x80;
    *(uint8_t*)0x7fff001fef1a = 0x1a;
    *(uint8_t*)0x7fff001fef19 = 0x27;
    *(uint64_t*)0x7fff001fef18 = 0x1801a277c;

    // 0x92ccbf96d5f558c9: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t806;
    *(uint8_t*)0x92ccbf96d5f558c9 = t806;

    // 0x92ccbf96d5f558cb: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t807;
    *(uint8_t*)0x92ccbf96d5f558c9 = t807;

    // 0x92ccbf96d5f558cd: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t808;
    *(uint8_t*)0x92ccbf96d5f558c9 = t808;

    // 0x92ccbf96d5f558cf: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t809;
    *(uint8_t*)0x92ccbf96d5f558c9 = t809;

    // 0x92ccbf96d5f558d1: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t810;
    *(uint8_t*)0x92ccbf96d5f558c9 = t810;

    // 0x92ccbf96d5f558d3: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t811;
    *(uint8_t*)0x92ccbf96d5f558c9 = t811;

    // 0x92ccbf96d5f558d5: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t812;
    *(uint8_t*)0x92ccbf96d5f558c9 = t812;

    // 0x92ccbf96d5f558d7: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t813;
    *(uint8_t*)0x92ccbf96d5f558c9 = t813;

    // 0x92ccbf96d5f558d9: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t814;
    *(uint8_t*)0x92ccbf96d5f558c9 = t814;

    // 0x92ccbf96d5f558db: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t815;
    *(uint8_t*)0x92ccbf96d5f558c9 = t815;

    // 0x92ccbf96d5f558dd: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t816;
    *(uint8_t*)0x92ccbf96d5f558c9 = t816;

    // 0x92ccbf96d5f558df: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t817;
    *(uint8_t*)0x92ccbf96d5f558c9 = t817;

    // 0x92ccbf96d5f558e1: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t818;
    *(uint8_t*)0x92ccbf96d5f558c9 = t818;

    // 0x92ccbf96d5f558e3: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t819;
    *(uint8_t*)0x92ccbf96d5f558c9 = t819;

    // 0x92ccbf96d5f558e5: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t820;
    *(uint8_t*)0x92ccbf96d5f558c9 = t820;

    // 0x92ccbf96d5f558e7: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t821;
    *(uint8_t*)0x92ccbf96d5f558c9 = t821;

    // 0x92ccbf96d5f558e9: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t822;
    *(uint8_t*)0x92ccbf96d5f558c9 = t822;

    // 0x92ccbf96d5f558eb: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t823;
    *(uint8_t*)0x92ccbf96d5f558c9 = t823;

    // 0x92ccbf96d5f558ed: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t824;
    *(uint8_t*)0x92ccbf96d5f558c9 = t824;

    // 0x92ccbf96d5f558ef: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t825;
    *(uint8_t*)0x92ccbf96d5f558c9 = t825;

    // 0x92ccbf96d5f558f1: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t826;
    *(uint8_t*)0x92ccbf96d5f558c9 = t826;

    // 0x92ccbf96d5f558f3: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t827;
    *(uint8_t*)0x92ccbf96d5f558c9 = t827;

    // 0x92ccbf96d5f558f5: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t828;
    *(uint8_t*)0x92ccbf96d5f558c9 = t828;

    // 0x92ccbf96d5f558f7: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t829;
    *(uint8_t*)0x92ccbf96d5f558c9 = t829;

    // 0x92ccbf96d5f558f9: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t830;
    *(uint8_t*)0x92ccbf96d5f558c9 = t830;

    // 0x92ccbf96d5f558fb: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t831;
    *(uint8_t*)0x92ccbf96d5f558c9 = t831;

    // 0x92ccbf96d5f558fd: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t832;
    *(uint8_t*)0x92ccbf96d5f558c9 = t832;

    // 0x92ccbf96d5f558ff: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t833;
    *(uint8_t*)0x92ccbf96d5f558c9 = t833;

    // 0x92ccbf96d5f55901: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t834;
    *(uint8_t*)0x92ccbf96d5f558c9 = t834;

    // 0x92ccbf96d5f55903: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t835;
    *(uint8_t*)0x92ccbf96d5f558c9 = t835;

    // 0x92ccbf96d5f55905: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t836;
    *(uint8_t*)0x92ccbf96d5f558c9 = t836;

    // 0x92ccbf96d5f55907: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t837;
    *(uint8_t*)0x92ccbf96d5f558c9 = t837;

    // 0x92ccbf96d5f55909: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t838;
    *(uint8_t*)0x92ccbf96d5f558c9 = t838;

    // 0x92ccbf96d5f5590b: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t839;
    *(uint8_t*)0x92ccbf96d5f558c9 = t839;

    // 0x92ccbf96d5f5590d: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t840;
    *(uint8_t*)0x92ccbf96d5f558c9 = t840;

    // 0x92ccbf96d5f5590f: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t841;
    *(uint8_t*)0x92ccbf96d5f558c9 = t841;

    // 0x92ccbf96d5f55911: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t842;
    *(uint8_t*)0x92ccbf96d5f558c9 = t842;

    // 0x92ccbf96d5f55913: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t843;
    *(uint8_t*)0x92ccbf96d5f558c9 = t843;

    // 0x92ccbf96d5f55915: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t844;
    *(uint8_t*)0x92ccbf96d5f558c9 = t844;

    // 0x92ccbf96d5f55917: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t845;
    *(uint8_t*)0x92ccbf96d5f558c9 = t845;

    // 0x92ccbf96d5f55919: add byte ptr [rax], al
    *(uint8_t*)0x92ccbf96d5f558c9 = t846;
    *(uint8_t*)0x92ccbf96d5f558c9 = t846;
```
