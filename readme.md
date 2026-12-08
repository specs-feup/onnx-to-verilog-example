# onnx-to-verilog Example

An example of the usage of [onnx-to-verilog](https://github.com/specs-feup/onnx-to-verilog) in [FuseSoC](https://fusesoc.readthedocs.io/en/stable/index.html).

## Understanding

FuseSoC cores are a mechanism built into FuseSoC that allow the generation of core files during the setup phase. This generator adds support for ONNX to C and C to Verilog compilation. Its configuration must include the input and output files and a list of steps to execute.

In this example, we aim to compile an ONNX model `model.onnx` into Verilog and place it into the final design as `model.v`. We therefore have to create a `.core` file that configures the generator. In this case, the file is under `specs/onnx-to-verilog/onnx-to-verilog.core`. We start by declaring the generator:

```
generators:
  onnx-to-verilog-generator:
    interpreter: onnx-to-verilog
    command: ""
    cache_type: input
    file_input_parameters: input
```

Next, we declare an instance of this generator with its own parameters:

```
generate:
  onnx-to-verilog:
    generator: onnx-to-verilog-generator
    parameters:
        input: model.onnx
        output: model.v
        steps: [onnx-to-c, c-to-verilog]
        bambu_arguments:
            --clock-period: 25
            --clock-name: clk
            --disable-reg-init-value:
            -v4:
```

Finally, in the `generate` parameter of the target, we indicate that we want to use the generator instance:

```
generate: [onnx-to-verilog]
```

A `model.v` file will be automatically included in the design by FuseSoC. For more details on the usage of generators, refer to the [FuseSoC documentation](https://fusesoc.readthedocs.io/en/stable/user/build_system/generators.html).

> You'll notice on the `.core` file that `icarus` was defined as the backend tool. This choice is arbitrary, since _onnx-to-verilog_ only operates during the setup phase. We have to provide one backend, though, since FuseSoC will refuse to run without one, but by running with `--setup` (see next section) we ensure that the backend is not called.

## Running

With both _fusesoc_ and _onnx-to-verilog_ installed, you should first add the `specs` library of cores to the registry:

```
fusesoc library add specs
```

Then, run with the following command:

```
fusesoc run --setup specs:onnx-to-verilog:example
```

After the setup phase terminates, the `build` directory will now include a `model.v` file that can be used by the backend for synthesis.
