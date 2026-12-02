# Status: active
# Tag: Synthesizer
# Type: Plugin, LV2, MODGUI
# Category: Synthesizer

# Global variables for github repository
%global commit0 6a0011d4008baba9e6b523f448c5143259dcd998
%global gittag0 main
%global shortcommit0 %(c=%{commit0}; echo ${c:0:7})

Name: mod-gsynth-plugins
Version: 0.1.%{shortcommit0}
Release: 1%{?dist}
Summary: MOD GSynth guitar/bass synth plugins (LV2), generated from MOD's GSYNTH pedalboards
License: GPL-3.0-or-later
URL: https://github.com/mod-audio/mod-gsynth-plugins
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

Source0: https://github.com/mod-audio/%{name}/archive/%{commit0}.tar.gz#/%{name}-%{shortcommit0}.tar.gz

BuildRequires: gcc gcc-c++
BuildRequires: cmake
BuildRequires: lv2-devel
BuildRequires: fftw-devel

%description
Guitar and bass synthesizer plugins for MOD devices, made from MOD Audio's GSYNTH pedalboards:
each plugin turns the notes you play into a synth voice, with the pedalboard's whole signal
chain inside one plugin.

%prep
%autosetup -n %{name}-%{commit0}

%build

PLUGIN_LIST="mod-gsynth-acid-bass
mod-gsynth-bassline
mod-gsynth-flexible
mod-gsynth-minor-dub
mod-gsynth"

for PLUGIN in $PLUGIN_LIST
do
    pushd $PLUGIN
    %cmake
    %cmake_build
    popd
done

%install

PLUGIN_LIST="mod-gsynth-acid-bass
mod-gsynth-bassline
mod-gsynth-flexible
mod-gsynth-minor-dub
mod-gsynth"

for PLUGIN in $PLUGIN_LIST
do
    pushd $PLUGIN
    %cmake_install
    popd
done

# Add executable bit to so files
find %{buildroot}/%{_libdir}/lv2/ -name "*.so" -exec chmod +x {} \;

%files
%doc README.md
%license LICENSE
%{_libdir}/lv2/*

%changelog
* Tue Dec 01 2026 Yann Collette <ycollette.nospam@free.fr> - 0.1.6a0011d4-1
- Initial build
