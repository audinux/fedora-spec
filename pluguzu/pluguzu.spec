# Status: active
# Tag: Tool
# Type: Plugin, Standalone, VST, VST3, CLAP
# Category: Audio, Tool

%global debug_package %{nil}
# Problem with an empty rpath not detected on Fedora 44 and 45
%if 0%{?fedora} <= 43
%global __brp_check_rpaths %{nil}
%endif

%global commit0 a3bd1efe4a8eb030d6d0c3359c2fd24a59f87dcc

Name: pluguzu
Version: 0.0.1
Release: 5%{?dist}
Summary: A standalone live coding text editor
License: GPL-3.0-or-later
URL: https://codeberg.org/TristanCacqueray/pluguzu
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

Source0: https://codeberg.org/TristanCacqueray/pluguzu/archive/%{commit0}.tar.gz#/%{name}-%{version}.tar.gz

BuildRequires: gcc gcc-c++
BuildRequires: rustup
BuildRequires: cmake
BuildRequires: python3
BuildRequires: patchelf
BuildRequires: chrpath
BuildRequires: ghc
BuildRequires: cabal-install
BuildRequires: perl-interpreter
BuildRequires: git
BuildRequires: alsa-lib-devel
BuildRequires: xcb-util-wm-devel
BuildRequires: libXcursor-devel
BuildRequires: mesa-libGL-devel
BuildRequires: libsamplerate-devel
BuildRequires: libX11-devel
BuildRequires: openssl-devel
BuildRequires: pkgconfig(jack)
BuildRequires: alsa-lib-devel
BuildRequires: libXext-devel
BuildRequires: libXrandr-devel
BuildRequires: libXfixes-devel
BuildRequires: libxkbcommon-x11-devel
BuildRequires: dbus-devel
BuildRequires: libsndfile-devel
BuildRequires: wayland-devel

Requires: license-%{name}
Requires: common-%{name}

%description
The goal of pluguzu is to provide an easy to use environment to perform live code.
The project presently integrates the Tidal code interpreter, the Mondo evaluator,
and the Dough synth so that it can be used out of the box without configuring
external services.
Pluguzu can be used as a regular text editor, connecting directly to the system's
audio and MIDI ports, but it can also be loaded inside a Digital Audio Workstation
(DAW) as a CLAP plugin (or VST3).

%package -n license-%{name}
Summary: License and documentation for %{name}
License: GPL-3.0-or-later

%description -n license-%{name}
License and documentation for %{name}

%package -n common-%{name}
Summary: Common files for for %{name}
License: GPL-3.0-or-later
Requires: ghc

%description -n common-%{name}
Common files for %{name}

%package -n vst3-%{name}
Summary: VST3 version of %{name}
License: GPL-3.0-or-later
Requires: license-%{name}
Requires: common-%{name}

%description -n vst3-%{name}
VST3 version of %{name}

%package -n clap-%{name}
Summary: CLAP version of %{name}
License: GPL-3.0-or-later
Requires: license-%{name}
Requires: common-%{name}

%description -n clap-%{name}
CLAP version of %{name}

%prep
%autosetup -n pluguzu

%ifarch aarch64
sed -i -e "s/x86_64-linux/%{_target}/g" Makefile
%endif

%build


%set_build_flags

# Do NOT export RUSTFLAGS before this point: cargo ignores the project's
# own .cargo/config.toml rustflags (which add "-L bin" and an $ORIGIN
# rpath, both required to link against the GHC-built libpluguzu.so
# symlinked into bin/) whenever the RUSTFLAGS environment variable is set,
# since env RUSTFLAGS fully replaces config-file rustflags instead of
# merging with them.

export CWD=`pwd`
export RUSTUP_HOME="$CWD/rustup"
export CARGO_HOME="$CWD/cargo"
# rustup-init -y --no-modify-path --default-toolchain=1.76.0-x86_64-unknown-linux-gnu
# rustup-init -y --no-modify-path --default-toolchain=nightly-x86_64-unknown-linux-gnu
# source cargo/env
# rustup target list

%ifarch x86_64
rustup-init -y --no-modify-path --default-toolchain nightly-x86_64-unknown-linux-gnu
%endif
%ifarch aarch64
rustup-init -y --no-modify-path --default-toolchain nightly-aarch64-unknown-linux-gnu
%endif
source cargo/env

PWD=`pwd`
export HOME=$PWD
export XDG_DATA_HOME=$PWD/.local/share

cabal update

export LD_LIBRARY_PATH=$PWD/bin:$LD_LIBRARY_PATH

# Even without our own RUSTFLAGS export, the project's own
# .cargo/config.toml target-specific rustflags (-L bin, the $ORIGIN rpath)
# turned out not to be picked up in this build environment by the time
# `cargo xtask bundle` reaches the final `cargo build` for the pluguzu
# crate (its link command ends up with neither flag), so set them here
# explicitly instead of relying on the config file. Use an absolute path
# for -L so it doesn't depend on the xtask bundler's own working directory.
export RUSTFLAGS="-C link-arg=-Wl,-rpath,\$ORIGIN -L $CWD/bin"

%make_build -j1

%install

%make_install

# Use patchelf rather than chrpath: GHC bakes one rpath directory entry
# per Haskell dependency (~50 for this project, one per cabal store
# package), and chrpath is only able to overwrite an existing rpath
# string in place -- it fails ("number of rpath exceeded 7" or similar)
# once the original rpath is that large, and it cannot add one from
# scratch either (e.g. after a "chrpath --delete"). patchelf has no such
# limitation.
install -m 755 -d %{buildroot}/%{_libdir}/pluguzu/
install -m 755 bin/libpluguzu.so %{buildroot}/%{_libdir}/pluguzu/
find "$PWD" -type f -name 'libHS*.so' -exec install -m 755 -t %{buildroot}/%{_libdir}/pluguzu/ {} +

GHCLIBDIR=$(ghc --print-libdir)
GHCBOOTDIR=$(find "$GHCLIBDIR" -maxdepth 1 -type d -name '*-inplace')
chrpath --delete %{buildroot}/%{_libdir}/pluguzu/*.so
patchelf --set-rpath "%{_libdir}/pluguzu:$GHCBOOTDIR" %{buildroot}/%{_libdir}/pluguzu/libpluguzu.so

install -m 755 -d %{buildroot}/%{_bindir}/
install -m 755 bin/pluguzu %{buildroot}/%{_bindir}/
chrpath --delete %{buildroot}/%{_bindir}/pluguzu
patchelf --set-rpath "%{_libdir}/pluguzu:$GHCBOOTDIR" %{buildroot}/%{_bindir}/pluguzu

install -m 755 -d %{buildroot}/%{_libdir}/clap/
install -m 755 bin/pluguzu.clap %{buildroot}/%{_libdir}/clap/
chrpath --delete %{buildroot}/%{_libdir}/clap/pluguzu.clap
patchelf --set-rpath "%{_libdir}/pluguzu:$GHCBOOTDIR" %{buildroot}/%{_libdir}/clap/pluguzu.clap

install -m 755 -d %{buildroot}/%{_libdir}/vst3/
# cp -L: the vst3 bundle's internal libpluguzu.so is a symlink created at
# build time pointing into the ephemeral BUILD tree; dereference it into
# a real, independent copy instead of carrying a dangling symlink into
# the package. Being an independent copy of the GHC-built library, it
# still needs the same rpath fix as the bundled one (not excluded from
# chrpath/patchelf below): it still relies on the bundled libHS*.so
# dependencies and GHC boot libs living in %{_libdir}/pluguzu, which
# aren't duplicated into the vst3 bundle itself.
cp -raL bin/pluguzu.vst3 %{buildroot}/%{_libdir}/vst3/
chrpath --delete `find %{buildroot}/%{_libdir}/vst3/ -name "*.so"`
patchelf --set-rpath "%{_libdir}/pluguzu:$GHCBOOTDIR" `find %{buildroot}/%{_libdir}/vst3/ -name "*.so"`

%files
%{_bindir}/*

%files -n common-%{name}
%{_libdir}/*

%files -n license-%{name}
%doc README.md CHANGELOG.md pluguzu-presets.md
%license LICENSE

%files -n vst3-%{name}
%{_libdir}/vst3/*

%files -n clap-%{name}
%{_libdir}/clap/*

%changelog
* Thu Dec 10 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-5
- The vst3 bundle's internal libpluguzu.so is now dereferenced into a
  real copy via "cp -L" instead of carrying a symlink, but the
  chrpath/patchelf commands were still explicitly excluding any file
  named libpluguzu.so (a leftover from when it was a symlink that didn't
  need rpath rewriting). That left this real, independent copy with its
  original ~50-entry GHC-baked rpath untouched, which check-rpaths
  correctly flagged as invalid. Stop excluding it so it gets the same
  rpath fix as the rest of the bundle.
- Re-add "Requires: ghc" on common-%{name}, dropped by mistake in a
  prior edit; still needed since the bundled libraries' rpath points at
  GHC's boot-library dir at runtime.

* Wed Dec 09 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-4
- chrpath -r (0.0.1-4) failed with a "number of rpath exceeded 7"-style
  error: GHC bakes one rpath directory entry per Haskell dependency
  (~50 for this project), and chrpath can only overwrite an existing
  rpath string in place, not grow/rewrite one with that many entries,
  nor add one from scratch after a delete. Switch to patchelf
  --set-rpath, which has no such limitation.

* Fri Dec 04 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-3
- Dropping RUSTFLAGS (0.0.1-2) wasn't enough: the project's own
  .cargo/config.toml target-specific rustflags ("-L bin" and the $ORIGIN
  rpath) still don't end up on the final `cargo build` link command run
  by `cargo xtask bundle` in this environment. Export RUSTFLAGS
  explicitly instead, replicating what the config file asks for, using
  an absolute path for -L so it's independent of the xtask bundler's cwd.

* Fri Dec 04 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-2
- Stop exporting RUSTFLAGS in %%build: it silently overrides (instead of
  merging with) the project's own .cargo/config.toml rustflags, which
  supplies "-L bin" and an $ORIGIN rpath needed to link against the
  GHC-built libpluguzu.so. This caused the build to fail with
  "rust-lld: error: unable to find library -lpluguzu".

* Thu Dec 03 2026 Yann Collette <ycollette.nospam@free.fr> - 0.0.1-1
- Initial spec file
