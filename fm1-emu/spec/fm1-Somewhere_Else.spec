# Status: active
# Tag: Firmware, Other
# Type: FM1
# Category: Synthesizer
# Screenshot: fm1-Somewhere_Else.webp

Name: fm1-Somewhere_Else
Version: 1.9
Release: 1%{?dist}
Summary: A musical road trip with a soundtrack that writes itself. Tune into ten musical genres as you drive, discover stories along the way or compose your own mixtapes with the generative groovebox.
License: GPL-3.0
URL: https://github.com/MammothCheese/somewhereelse
ExclusiveArch: x86_64 aarch64

Vendor:       Audinux
Distribution: Audinux

BuildArch: noarch

Source0: https://thefirmwarehub.com/fw/somewhereelse-1.9.fwsc

%description
A musical road trip with a soundtrack that writes itself. Tune into ten musical genres as you drive, discover stories along the way or compose your own mixtapes with the generative groovebox.

%prep
%setup -T -c -n fm1-%{name}

%install

install -m755 -d %{buildroot}/%{_datadir}/fm1-firmware/
install -m644 %{SOURCE0} %{buildroot}/%{_datadir}/fm1-firmware/

%files
%{_datadir}/fm1-firmware/*

%changelog
* Wed Dec 30 2026 Yann Collette <ycollette.nospam@free.fr> - 1.9-1
- update to Wed Dec 30 2026-1