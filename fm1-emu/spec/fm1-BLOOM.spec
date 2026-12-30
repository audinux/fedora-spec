# Status: active
# Tag: Firmware, Synthesizer
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-BLOOM.webp

Name: fm1-BLOOM
Version: 0.7
Release: 1%{?dist}
Summary: Physical models instead of FM: strings that bend with how hard you hit, gongs that bloom, bowls you bow by leaning on a key, drums, and a tape deck of old film voices and of your own sounds, cut into slices on a web page and loaded over USB, through a fracturing delay and a freezable room. A…
License: MPL-2.0
URL: https://github.com/alextrzyna/fm1-bloom
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/bloom-0.7.fwsc

%description
Physical models instead of FM: strings that bend with how hard you hit, gongs that bloom, bowls you bow by leaning on a key, drums, and a tape deck of old film voices and of your own sounds, cut into slices on a web page and loaded over USB, through a fracturing delay and a freezable room. A…

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 0.7-1
- update to Wed Dec 30 2026-1